/*
 * hwsim_race_repro.c
 *
 * Goal: try to reproduce a lifetime race in mac80211_hwsim by concurrently:
 *  - creating a radio with a known perm addr
 *  - spamming HWSIM_CMD_FRAME (which does addr->data lookup)
 *  - deleting the radio (HWSIM_CMD_DEL_RADIO)
 *
 * This program intentionally avoids libnl; it speaks generic netlink directly.
 *
 * Build (inside guest or on host for static copy into initramfs):
 *   gcc -O2 -pthread hwsim_race_repro.c -o hwsim_race_repro
 *
 * Usage:
 *   ./hwsim_race_repro [seconds]
 */

#define _GNU_SOURCE
#include <errno.h>
#include <linux/genetlink.h>
#include <linux/netlink.h>
#include <linux/rtnetlink.h>
#include <net/if.h>
#include <pthread.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/time.h>
#include <sys/types.h>
#include <time.h>
#include <unistd.h>

/* Copy from drivers/net/wireless/virtual/mac80211_hwsim.h (uapi-like) */
enum hwsim_commands {
  HWSIM_CMD_UNSPEC,
  HWSIM_CMD_REGISTER,
  HWSIM_CMD_FRAME,
  HWSIM_CMD_TX_INFO_FRAME,
  HWSIM_CMD_NEW_RADIO,
  HWSIM_CMD_DEL_RADIO,
  HWSIM_CMD_GET_RADIO,
  HWSIM_CMD_ADD_MAC_ADDR,
  HWSIM_CMD_DEL_MAC_ADDR,
  HWSIM_CMD_START_PMSR,
  HWSIM_CMD_ABORT_PMSR,
  HWSIM_CMD_REPORT_PMSR,
  __HWSIM_CMD_MAX,
};

enum hwsim_attrs {
  HWSIM_ATTR_UNSPEC,
  HWSIM_ATTR_ADDR_RECEIVER,
  HWSIM_ATTR_ADDR_TRANSMITTER,
  HWSIM_ATTR_FRAME,
  HWSIM_ATTR_FLAGS,
  HWSIM_ATTR_RX_RATE,
  HWSIM_ATTR_SIGNAL,
  HWSIM_ATTR_TX_INFO,
  HWSIM_ATTR_COOKIE,
  HWSIM_ATTR_CHANNELS,
  HWSIM_ATTR_RADIO_ID,
  HWSIM_ATTR_REG_HINT_ALPHA2,
  HWSIM_ATTR_REG_CUSTOM_REG,
  HWSIM_ATTR_REG_STRICT_REG,
  HWSIM_ATTR_SUPPORT_P2P_DEVICE,
  HWSIM_ATTR_USE_CHANCTX,
  HWSIM_ATTR_DESTROY_RADIO_ON_CLOSE,
  HWSIM_ATTR_RADIO_NAME,
  HWSIM_ATTR_NO_VIF,
  HWSIM_ATTR_FREQ,
  HWSIM_ATTR_PAD,
  HWSIM_ATTR_TX_INFO_FLAGS,
  HWSIM_ATTR_PERM_ADDR,
  HWSIM_ATTR_IFTYPE_SUPPORT,
  HWSIM_ATTR_CIPHER_SUPPORT,
  HWSIM_ATTR_MLO_SUPPORT,
  HWSIM_ATTR_PMSR_SUPPORT,
  HWSIM_ATTR_PMSR_REQUEST,
  HWSIM_ATTR_PMSR_RESULT,
  HWSIM_ATTR_MULTI_RADIO,
  HWSIM_ATTR_SUPPORT_NAN_DEVICE,
  __HWSIM_ATTR_MAX,
};

static inline int nlmsg_align_int(int len) { return NLMSG_ALIGN(len); }
static inline int nla_align_int(int len) { return NLA_ALIGN(len); }

/* Some environments don't expose these helper macros to userspace; define them. */
#ifndef NLA_DATA
#define NLA_DATA(nla) ((void *)((char *)(nla) + NLA_HDRLEN))
#endif
#ifndef NLA_PAYLOAD
#define NLA_PAYLOAD(nla_len) ((int)(nla_len) - NLA_HDRLEN)
#endif
#ifndef NLA_OK
#define NLA_OK(nla, len) \
  ((len) >= (int)sizeof(struct nlattr) && \
   (nla)->nla_len >= sizeof(struct nlattr) && \
   (nla)->nla_len <= (len))
#endif
#ifndef NLA_NEXT
#define NLA_NEXT(nla, len) \
  ((len) -= NLA_ALIGN((nla)->nla_len), \
   (struct nlattr *)(((char *)(nla)) + NLA_ALIGN((nla)->nla_len)))
#endif

static void *nlmsg_tail(struct nlmsghdr *nlh) {
  return (void *)((char *)nlh + nlmsg_align_int(nlh->nlmsg_len));
}

static int nla_put(struct nlmsghdr *nlh, int maxlen, int type, const void *data, int datalen) {
  int len = NLA_HDRLEN + datalen;
  int aligned = nla_align_int(len);
  if ((int)nlh->nlmsg_len + aligned > maxlen) return -EMSGSIZE;
  struct nlattr *nla = (struct nlattr *)nlmsg_tail(nlh);
  nla->nla_type = type;
  nla->nla_len = len;
  memcpy((char *)nla + NLA_HDRLEN, data, datalen);
  memset((char *)nla + len, 0, aligned - len);
  nlh->nlmsg_len += aligned;
  return 0;
}

static int nla_put_u32(struct nlmsghdr *nlh, int maxlen, int type, uint32_t v) {
  return nla_put(nlh, maxlen, type, &v, sizeof(v));
}

static int nla_put_u64(struct nlmsghdr *nlh, int maxlen, int type, uint64_t v) {
  return nla_put(nlh, maxlen, type, &v, sizeof(v));
}

static int nla_put_flag(struct nlmsghdr *nlh, int maxlen, int type) {
  struct nlattr flag = { .nla_type = (uint16_t)type, .nla_len = NLA_HDRLEN };
  return nla_put(nlh, maxlen, type, &flag, 0);
}

static int genl_get_family_id(int fd, uint32_t portid, const char *family_name) {
  char buf[4096];
  memset(buf, 0, sizeof(buf));
  struct nlmsghdr *nlh = (struct nlmsghdr *)buf;
  struct genlmsghdr *ghdr;

  nlh->nlmsg_len = NLMSG_LENGTH(GENL_HDRLEN);
  nlh->nlmsg_type = GENL_ID_CTRL;
  nlh->nlmsg_flags = NLM_F_REQUEST;
  nlh->nlmsg_seq = 1;
  nlh->nlmsg_pid = portid;

  ghdr = (struct genlmsghdr *)NLMSG_DATA(nlh);
  ghdr->cmd = CTRL_CMD_GETFAMILY;
  ghdr->version = 1;

  if (nla_put(nlh, (int)sizeof(buf), CTRL_ATTR_FAMILY_NAME, family_name, (int)strlen(family_name) + 1) != 0) {
    return -1;
  }

  struct sockaddr_nl sa = { .nl_family = AF_NETLINK };
  struct iovec iov = { .iov_base = nlh, .iov_len = nlh->nlmsg_len };
  struct msghdr msg = { .msg_name = &sa, .msg_namelen = sizeof(sa), .msg_iov = &iov, .msg_iovlen = 1 };
  if (sendmsg(fd, &msg, 0) < 0) return -1;

  ssize_t r = recv(fd, buf, sizeof(buf), 0);
  if (r < 0) return -1;
  for (struct nlmsghdr *h = (struct nlmsghdr *)buf; NLMSG_OK(h, (unsigned)r); h = NLMSG_NEXT(h, r)) {
    if (h->nlmsg_type == NLMSG_ERROR) return -1;
    if (h->nlmsg_type != GENL_ID_CTRL) continue;
    struct genlmsghdr *gh = (struct genlmsghdr *)NLMSG_DATA(h);
    int attrlen = h->nlmsg_len - NLMSG_LENGTH(GENL_HDRLEN);
    struct nlattr *attr = (struct nlattr *)((char *)gh + GENL_HDRLEN);
    for (; NLA_OK(attr, attrlen); attr = NLA_NEXT(attr, attrlen)) {
      if (attr->nla_type == CTRL_ATTR_FAMILY_ID) {
        uint16_t id = *(uint16_t *)NLA_DATA(attr);
        return (int)id;
      }
    }
  }
  return -1;
}

static int genl_send_recv_simple(int fd, uint32_t portid, int family_id, uint8_t cmd, uint16_t flags,
                                char *reqbuf, size_t reqbuf_len,
                                char *respbuf, size_t respbuf_len) {
  struct nlmsghdr *nlh = (struct nlmsghdr *)reqbuf;
  memset(reqbuf, 0, reqbuf_len);
  nlh->nlmsg_len = NLMSG_LENGTH(GENL_HDRLEN);
  nlh->nlmsg_type = (uint16_t)family_id;
  nlh->nlmsg_flags = (uint16_t)(NLM_F_REQUEST | flags);
  nlh->nlmsg_seq = (uint32_t)random();
  nlh->nlmsg_pid = portid;

  struct genlmsghdr *gh = (struct genlmsghdr *)NLMSG_DATA(nlh);
  gh->cmd = cmd;
  gh->version = 1;

  struct sockaddr_nl sa = { .nl_family = AF_NETLINK };
  struct iovec iov = { .iov_base = nlh, .iov_len = nlh->nlmsg_len };
  struct msghdr msg = { .msg_name = &sa, .msg_namelen = sizeof(sa), .msg_iov = &iov, .msg_iovlen = 1 };
  if (sendmsg(fd, &msg, 0) < 0) return -1;

  ssize_t r = recv(fd, respbuf, respbuf_len, 0);
  if (r < 0) return -1;
  return (int)r;
}

static int parse_nlmsg_error(const char *buf, int len) {
  ssize_t r = len;
  for (struct nlmsghdr *h = (struct nlmsghdr *)buf; NLMSG_OK(h, (unsigned)r); h = NLMSG_NEXT(h, r)) {
    if (h->nlmsg_type == NLMSG_ERROR) {
      struct nlmsgerr *e = (struct nlmsgerr *)NLMSG_DATA(h);
      return e->error; /* 0 == ACK */
    }
  }
  return 0;
}

static int parse_u32_attr_from_reply(const char *buf, int len, int want_attr, uint32_t *out) {
  ssize_t r = len;
  for (struct nlmsghdr *h = (struct nlmsghdr *)buf; NLMSG_OK(h, (unsigned)r); h = NLMSG_NEXT(h, r)) {
    if (h->nlmsg_type == NLMSG_ERROR) return -1;
    struct genlmsghdr *gh = (struct genlmsghdr *)NLMSG_DATA(h);
    int attrlen = h->nlmsg_len - NLMSG_LENGTH(GENL_HDRLEN);
    struct nlattr *attr = (struct nlattr *)((char *)gh + GENL_HDRLEN);
    for (; NLA_OK(attr, attrlen); attr = NLA_NEXT(attr, attrlen)) {
      if (attr->nla_type == want_attr && NLA_PAYLOAD(attr->nla_len) >= (int)sizeof(uint32_t)) {
        memcpy(out, NLA_DATA(attr), sizeof(uint32_t));
        return 0;
      }
    }
  }
  return -1;
}

static volatile int g_stop = 0;
static int g_fd_wmediumd = -1;
static int g_fd_admin = -1;
static uint32_t g_portid_wmediumd = 0;
static uint32_t g_portid_admin = 0;
static int g_family = -1;
static uint32_t g_radio_id = 0;
static uint8_t g_mac[6] = {0x02,0x00,0x00,0x00,0x00,0x01};

struct radio_entry {
  uint32_t id;
  char phy[32];
  uint8_t mac[6];
};

static pthread_mutex_t g_radios_mu = PTHREAD_MUTEX_INITIALIZER;
static struct radio_entry g_radios[256];
static int g_radios_n = 0;

static volatile uint64_t g_sent_frame = 0;
static volatile uint64_t g_sent_pmsr = 0;
static volatile uint64_t g_sent_del = 0;
static volatile uint64_t g_ack_err_wm = 0;
static volatile uint64_t g_ack_err_admin = 0;

static void log_nlmsgerr(const char *tag, const char *buf, int len) {
  ssize_t r = len;
  for (struct nlmsghdr *h = (struct nlmsghdr *)buf; NLMSG_OK(h, (unsigned)r); h = NLMSG_NEXT(h, r)) {
    if (h->nlmsg_type == NLMSG_ERROR) {
      struct nlmsgerr *e = (struct nlmsgerr *)NLMSG_DATA(h);
      if (e->error) {
        fprintf(stderr, "[%s] NLMSG_ERROR=%d (%s)\n", tag, e->error, strerror(-e->error));
      }
      return;
    }
  }
}

static uint32_t netlink_get_portid(int fd) {
  struct sockaddr_nl sa;
  socklen_t slen = sizeof(sa);
  memset(&sa, 0, sizeof(sa));
  if (getsockname(fd, (struct sockaddr *)&sa, &slen) != 0) return 0;
  return sa.nl_pid;
}

static int parse_hex_byte(const char *p) {
  char tmp[3] = {p[0], p[1], 0};
  return (int)strtoul(tmp, NULL, 16);
}

static int read_mac_from_sysfs_phy(const char *phyname, uint8_t out[6]) {
  char path[256];
  snprintf(path, sizeof(path), "/sys/class/ieee80211/%s/macaddress", phyname);
  FILE *f = fopen(path, "r");
  if (!f) return -1;
  char s[64];
  if (!fgets(s, sizeof(s), f)) {
    fclose(f);
    return -1;
  }
  fclose(f);
  /* format: xx:xx:xx:xx:xx:xx\n */
  if (strlen(s) < 17) return -1;
  for (int i = 0; i < 6; i++) {
    out[i] = (uint8_t)parse_hex_byte(&s[i * 3]);
  }
  return 0;
}

struct radio_info {
  uint32_t id;
  char name[32];
};

static int dump_one_radio_from_msg(struct nlmsghdr *h, struct radio_info *out) {
  if (h->nlmsg_type == NLMSG_ERROR) return -1;
  struct genlmsghdr *gh = (struct genlmsghdr *)NLMSG_DATA(h);
  int attrlen = h->nlmsg_len - NLMSG_LENGTH(GENL_HDRLEN);
  struct nlattr *attr = (struct nlattr *)((char *)gh + GENL_HDRLEN);
  uint32_t id = 0;
  char name[32] = {0};
  bool have_id = false, have_name = false;
  for (; NLA_OK(attr, attrlen); attr = NLA_NEXT(attr, attrlen)) {
    if (attr->nla_type == HWSIM_ATTR_RADIO_ID && NLA_PAYLOAD(attr->nla_len) >= (int)sizeof(uint32_t)) {
      memcpy(&id, NLA_DATA(attr), sizeof(uint32_t));
      have_id = true;
    } else if (attr->nla_type == HWSIM_ATTR_RADIO_NAME) {
      int n = NLA_PAYLOAD(attr->nla_len);
      if (n > 0) {
        if (n >= (int)sizeof(name)) n = (int)sizeof(name) - 1;
        memcpy(name, NLA_DATA(attr), n);
        name[n] = 0;
        have_name = true;
      }
    }
  }
  if (!have_id || !have_name) return -1;
  out->id = id;
  strncpy(out->name, name, sizeof(out->name) - 1);
  out->name[sizeof(out->name) - 1] = 0;
  return 0;
}

static int dump_first_radio(struct radio_info *out) {
  char req[4096];
  char resp[16384];
  struct nlmsghdr *nlh = (struct nlmsghdr *)req;
  memset(req, 0, sizeof(req));
  nlh->nlmsg_len = NLMSG_LENGTH(GENL_HDRLEN);
  nlh->nlmsg_type = (uint16_t)g_family;
  nlh->nlmsg_flags = (uint16_t)(NLM_F_REQUEST | NLM_F_DUMP);
  nlh->nlmsg_seq = (uint32_t)random();
  nlh->nlmsg_pid = g_portid_admin;
  struct genlmsghdr *gh = (struct genlmsghdr *)NLMSG_DATA(nlh);
  gh->cmd = HWSIM_CMD_GET_RADIO;
  gh->version = 1;

  struct sockaddr_nl sa = { .nl_family = AF_NETLINK };
  struct iovec iov = { .iov_base = nlh, .iov_len = nlh->nlmsg_len };
  struct msghdr msg = { .msg_name = &sa, .msg_namelen = sizeof(sa), .msg_iov = &iov, .msg_iovlen = 1 };
  if (sendmsg(g_fd_admin, &msg, 0) < 0) return -1;

  /* Read until NLMSG_DONE; take the first radio we can parse. */
  for (;;) {
    ssize_t r = recv(g_fd_admin, resp, sizeof(resp), 0);
    if (r < 0) return -1;
    ssize_t rr = r;
    for (struct nlmsghdr *h = (struct nlmsghdr *)resp; NLMSG_OK(h, (unsigned)rr); h = NLMSG_NEXT(h, rr)) {
      if (h->nlmsg_type == NLMSG_DONE) return -1;
      if (h->nlmsg_type == NLMSG_ERROR) return -1;
      if (dump_one_radio_from_msg(h, out) == 0) return 0;
    }
  }
}

static int refresh_radios(void) {
  struct radio_entry tmp[256];
  int n = 0;
  
  /* Use a private socket to avoid interference with other threads using global sockets */
  int fd = socket(AF_NETLINK, SOCK_RAW, NETLINK_GENERIC);
  if (fd < 0) return -1;
  struct sockaddr_nl local = { .nl_family = AF_NETLINK, .nl_pid = 0 };
  if (bind(fd, (struct sockaddr *)&local, sizeof(local)) < 0) {
    close(fd);
    return -1;
  }
  
  /* dump all radios (may require multiple recv) */
  char req[4096];
  char resp[16384];
  struct nlmsghdr *nlh = (struct nlmsghdr *)req;
  memset(req, 0, sizeof(req));
  nlh->nlmsg_len = NLMSG_LENGTH(GENL_HDRLEN);
  nlh->nlmsg_type = (uint16_t)g_family;
  nlh->nlmsg_flags = (uint16_t)(NLM_F_REQUEST | NLM_F_DUMP);
  nlh->nlmsg_seq = (uint32_t)random();
  nlh->nlmsg_pid = 0; /* let kernel ignore or use portid */
  struct genlmsghdr *gh = (struct genlmsghdr *)NLMSG_DATA(nlh);
  gh->cmd = HWSIM_CMD_GET_RADIO;
  gh->version = 1;

  struct sockaddr_nl sa = { .nl_family = AF_NETLINK };
  struct iovec iov = { .iov_base = nlh, .iov_len = nlh->nlmsg_len };
  struct msghdr msg = { .msg_name = &sa, .msg_namelen = sizeof(sa), .msg_iov = &iov, .msg_iovlen = 1 };
  if (sendmsg(fd, &msg, 0) < 0) {
    close(fd);
    return -1;
  }

  for (;;) {
    ssize_t r = recv(fd, resp, sizeof(resp), 0);
    if (r < 0) {
      close(fd);
      return -1;
    }
    ssize_t rr = r;
    for (struct nlmsghdr *h = (struct nlmsghdr *)resp; NLMSG_OK(h, (unsigned)rr); h = NLMSG_NEXT(h, rr)) {
      if (h->nlmsg_type == NLMSG_DONE) goto done;
      if (h->nlmsg_type == NLMSG_ERROR) goto done;
      struct radio_info ri;
      if (dump_one_radio_from_msg(h, &ri) == 0) {
        if (n < (int)(sizeof(tmp) / sizeof(tmp[0]))) {
          tmp[n].id = ri.id;
          strncpy(tmp[n].phy, ri.name, sizeof(tmp[n].phy) - 1);
          tmp[n].phy[sizeof(tmp[n].phy) - 1] = 0;
          if (read_mac_from_sysfs_phy(tmp[n].phy, tmp[n].mac) != 0) {
            /* keep entry but zero mac; sender will skip invalid */
            memset(tmp[n].mac, 0, sizeof(tmp[n].mac));
          }
          n++;
        }
      }
    }
  }

done:
  close(fd);
  pthread_mutex_lock(&g_radios_mu);
  g_radios_n = n;
  for (int i = 0; i < n; i++) g_radios[i] = tmp[i];
  pthread_mutex_unlock(&g_radios_mu);
  return n;
}

static int pick_radio(uint32_t *out_id, uint8_t out_mac[6]) {
  pthread_mutex_lock(&g_radios_mu);
  int n = g_radios_n;
  if (n <= 0) {
    pthread_mutex_unlock(&g_radios_mu);
    return -1;
  }
  int idx = (int)(random() % (unsigned)n);
  *out_id = g_radios[idx].id;
  memcpy(out_mac, g_radios[idx].mac, 6);
  pthread_mutex_unlock(&g_radios_mu);
  if (out_mac[0] == 0 && out_mac[1] == 0 && out_mac[2] == 0 &&
      out_mac[3] == 0 && out_mac[4] == 0 && out_mac[5] == 0)
    return -1;
  return 0;
}

static void *thread_recv_wm(void *arg) {
  (void)arg;
  char resp[8192];
  while (!g_stop) {
    ssize_t r = recv(g_fd_wmediumd, resp, sizeof(resp), MSG_DONTWAIT);
    if (r < 0) {
      if (errno == EAGAIN || errno == EWOULDBLOCK) {
        usleep(1000);
        continue;
      }
      perror("[wm] recv");
      usleep(1000);
      continue;
    }
    int err = parse_nlmsg_error(resp, (int)r);
    if (err) {
      g_ack_err_wm++;
      log_nlmsgerr("wm", resp, (int)r);
    }
  }
  return NULL;
}

static void *thread_recv_admin(void *arg) {
  (void)arg;
  char resp[8192];
  while (!g_stop) {
    ssize_t r = recv(g_fd_admin, resp, sizeof(resp), MSG_DONTWAIT);
    if (r < 0) {
      if (errno == EAGAIN || errno == EWOULDBLOCK) {
        usleep(1000);
        continue;
      }
      perror("[admin] recv");
      usleep(1000);
      continue;
    }
    int err = parse_nlmsg_error(resp, (int)r);
    if (err) {
      g_ack_err_admin++;
      log_nlmsgerr("admin", resp, (int)r);
    }
  }
  return NULL;
}

static void *thread_sender(void *arg) {
  (void)arg;
  char req[4096];
  uint8_t mac[6];
  uint32_t rid;
  uint64_t it = 0;

  while (!g_stop) {
    if ((it++ & 0x3FF) == 0) (void)refresh_radios();
    if (pick_radio(&rid, mac) != 0) continue;

    /* minimal 3-addr 802.11 header (24 bytes) */
    uint8_t frame[24];
    memset(frame, 0, sizeof(frame));
    memcpy(&frame[4], mac, 6);
    memcpy(&frame[10], mac, 6);
    memcpy(&frame[16], mac, 6);

    struct nlmsghdr *nlh = (struct nlmsghdr *)req;
    memset(req, 0, sizeof(req));
    nlh->nlmsg_len = NLMSG_LENGTH(GENL_HDRLEN);
    nlh->nlmsg_type = (uint16_t)g_family;
    nlh->nlmsg_flags = (uint16_t)(NLM_F_REQUEST | NLM_F_ACK);
    nlh->nlmsg_seq = (uint32_t)random();
    nlh->nlmsg_pid = g_portid_wmediumd;
    struct genlmsghdr *gh = (struct genlmsghdr *)NLMSG_DATA(nlh);
    gh->cmd = HWSIM_CMD_FRAME;
    gh->version = 1;

    /* Send to receiver addr (lookup key) */
    (void)nla_put(nlh, (int)sizeof(req), HWSIM_ATTR_ADDR_RECEIVER, mac, 6);
    /* transmitter addr (some paths use it for checks) */
    (void)nla_put(nlh, (int)sizeof(req), HWSIM_ATTR_ADDR_TRANSMITTER, mac, 6);
    /* frame content */
    (void)nla_put(nlh, (int)sizeof(req), HWSIM_ATTR_FRAME, frame, (int)sizeof(frame));
    /* rx_rate/signal are required in driver */
    (void)nla_put_u32(nlh, (int)sizeof(req), HWSIM_ATTR_RX_RATE, 0);
    (void)nla_put_u32(nlh, (int)sizeof(req), HWSIM_ATTR_SIGNAL, 0);
    /* include a frequency to exercise additional code paths */
    (void)nla_put_u32(nlh, (int)sizeof(req), HWSIM_ATTR_FREQ, 2412);
    /* flags */
    (void)nla_put_u32(nlh, (int)sizeof(req), HWSIM_ATTR_FLAGS, 0);

    struct sockaddr_nl sa = { .nl_family = AF_NETLINK };
    struct iovec iov = { .iov_base = nlh, .iov_len = nlh->nlmsg_len };
    struct msghdr msg = { .msg_name = &sa, .msg_namelen = sizeof(sa), .msg_iov = &iov, .msg_iovlen = 1 };
    if (sendmsg(g_fd_wmediumd, &msg, 0) >= 0) {
      g_sent_frame++;
    } else {
       if ((it & 0xFF) == 0) perror("[sender] sendmsg");
    }
  }
  return NULL;
}

static void *thread_pmsr(void *arg) {
  (void)arg;
  char req[4096];
  uint8_t mac[6];
  uint32_t rid;
  uint64_t it = 0;

  while (!g_stop) {
    if ((it++ & 0x3FF) == 0) (void)refresh_radios();
    if (pick_radio(&rid, mac) != 0) continue;

    struct nlmsghdr *nlh = (struct nlmsghdr *)req;
    memset(req, 0, sizeof(req));
    nlh->nlmsg_len = NLMSG_LENGTH(GENL_HDRLEN);
    nlh->nlmsg_type = (uint16_t)g_family;
    nlh->nlmsg_flags = (uint16_t)(NLM_F_REQUEST | NLM_F_ACK);
    nlh->nlmsg_seq = (uint32_t)random();
    nlh->nlmsg_pid = g_portid_wmediumd;
    struct genlmsghdr *gh = (struct genlmsghdr *)NLMSG_DATA(nlh);
    gh->cmd = HWSIM_CMD_REPORT_PMSR;
    gh->version = 1;

    (void)nla_put(nlh, (int)sizeof(req), HWSIM_ATTR_ADDR_TRANSMITTER, mac, 6);
    /* Provide an empty nested attribute; kernel will likely reject later, but after lookup/mutex_lock. */
    (void)nla_put(nlh, (int)sizeof(req), HWSIM_ATTR_PMSR_RESULT, NULL, 0);

    struct sockaddr_nl sa = { .nl_family = AF_NETLINK };
    struct iovec iov = { .iov_base = nlh, .iov_len = nlh->nlmsg_len };
    struct msghdr msg = { .msg_name = &sa, .msg_namelen = sizeof(sa), .msg_iov = &iov, .msg_iovlen = 1 };
    if (sendmsg(g_fd_wmediumd, &msg, 0) >= 0) g_sent_pmsr++;
  }
  return NULL;
}

static void *thread_deleter(void *arg) {
  (void)arg;
  char req[4096];
  uint8_t mac[6];
  uint32_t rid;
  uint64_t it = 0;
  while (!g_stop) {
    if ((it++ & 0xFF) == 0) (void)refresh_radios();
    if (pick_radio(&rid, mac) != 0) continue;

    struct nlmsghdr *nlh = (struct nlmsghdr *)req;
    memset(req, 0, sizeof(req));
    nlh->nlmsg_len = NLMSG_LENGTH(GENL_HDRLEN);
    nlh->nlmsg_type = (uint16_t)g_family;
    nlh->nlmsg_flags = (uint16_t)(NLM_F_REQUEST | NLM_F_ACK);
    nlh->nlmsg_seq = (uint32_t)random();
    nlh->nlmsg_pid = g_portid_admin;
    struct genlmsghdr *gh = (struct genlmsghdr *)NLMSG_DATA(nlh);
    gh->cmd = HWSIM_CMD_DEL_RADIO;
    gh->version = 1;

    /* avoid deleting radio 0 too aggressively; keep at least a few radios alive */
    if (rid == 0) continue;
    (void)nla_put_u32(nlh, (int)sizeof(req), HWSIM_ATTR_RADIO_ID, rid);

    struct sockaddr_nl sa = { .nl_family = AF_NETLINK };
    struct iovec iov = { .iov_base = nlh, .iov_len = nlh->nlmsg_len };
    struct msghdr msg = { .msg_name = &sa, .msg_namelen = sizeof(sa), .msg_iov = &iov, .msg_iovlen = 1 };
    if (sendmsg(g_fd_admin, &msg, 0) >= 0) g_sent_del++;
  }
  return NULL;
}

int main(int argc, char **argv) {
  int seconds = 20;
  if (argc > 1) seconds = atoi(argv[1]);
  if (seconds <= 0) seconds = 20;

  srandom((unsigned)time(NULL) ^ (unsigned)getpid());

  g_fd_wmediumd = socket(AF_NETLINK, SOCK_RAW, NETLINK_GENERIC);
  if (g_fd_wmediumd < 0) {
    perror("socket(NETLINK_GENERIC) wmediumd");
    return 2;
  }
  g_fd_admin = socket(AF_NETLINK, SOCK_RAW, NETLINK_GENERIC);
  if (g_fd_admin < 0) {
    perror("socket(NETLINK_GENERIC) admin");
    return 2;
  }

  /* Let kernel assign unique portids for each socket. */
  struct sockaddr_nl local = { .nl_family = AF_NETLINK, .nl_pid = 0 };
  if (bind(g_fd_wmediumd, (struct sockaddr *)&local, sizeof(local)) < 0) {
    perror("bind wmediumd");
    return 2;
  }
  if (bind(g_fd_admin, (struct sockaddr *)&local, sizeof(local)) < 0) {
    perror("bind admin");
    return 2;
  }

  g_portid_wmediumd = netlink_get_portid(g_fd_wmediumd);
  g_portid_admin = netlink_get_portid(g_fd_admin);
  if (!g_portid_wmediumd || !g_portid_admin) {
    fprintf(stderr, "failed to get netlink portid(s)\n");
    return 2;
  }

  g_family = genl_get_family_id(g_fd_admin, g_portid_admin, "MAC80211_HWSIM");
  if (g_family < 0) {
    fprintf(stderr, "failed to resolve genl family MAC80211_HWSIM (is mac80211_hwsim loaded?)\n");
    return 2;
  }
  printf("MAC80211_HWSIM family id = %d\n", g_family);
  fflush(stdout);

  /* register as wmediumd (so subsequent FRAME checks can pass) */
  {
    char req[4096], resp[8192];
    int rr = genl_send_recv_simple(g_fd_wmediumd, g_portid_wmediumd, g_family, HWSIM_CMD_REGISTER, (uint16_t)NLM_F_ACK,
                                   req, sizeof(req), resp, sizeof(resp));
    if (rr < 0) {
      perror("HWSIM_CMD_REGISTER");
    } else {
      (void)parse_nlmsg_error(resp, rr);
    }
  }

  {
    int n = refresh_radios();
    if (n <= 0) {
      fprintf(stderr, "failed to discover any existing radios via GET_RADIO dump\n");
      return 2;
    }
    /* keep legacy prints so the serial log is easy to grep */
    g_radio_id = g_radios[0].id;
    memcpy(g_mac, g_radios[0].mac, 6);
    printf("using existing radio id=%u name=%s mac=%02x:%02x:%02x:%02x:%02x:%02x\n",
           g_radio_id, g_radios[0].phy, g_mac[0], g_mac[1], g_mac[2], g_mac[3], g_mac[4], g_mac[5]);
    fflush(stdout);
  }

  pthread_t t1, t2, t3;
  pthread_t rx_wm, rx_admin;
  if (pthread_create(&rx_wm, NULL, thread_recv_wm, NULL) != 0) {
    perror("pthread_create(rx_wm)");
    return 2;
  }
  if (pthread_create(&rx_admin, NULL, thread_recv_admin, NULL) != 0) {
    perror("pthread_create(rx_admin)");
    return 2;
  }
  if (pthread_create(&t1, NULL, thread_sender, NULL) != 0) {
    perror("pthread_create(sender)");
    return 2;
  }
  if (pthread_create(&t2, NULL, thread_deleter, NULL) != 0) {
    perror("pthread_create(deleter)");
    return 2;
  }
  if (pthread_create(&t3, NULL, thread_pmsr, NULL) != 0) {
    perror("pthread_create(pmsr)");
    return 2;
  }

  for (int i = 0; i < seconds; i++) {
    sleep(1);
    fprintf(stderr,
            "[%d/%d] sent frame=%llu pmsr=%llu del=%llu ack_err(wm)=%llu ack_err(admin)=%llu\n",
            i + 1, seconds,
            (unsigned long long)g_sent_frame,
            (unsigned long long)g_sent_pmsr,
            (unsigned long long)g_sent_del,
            (unsigned long long)g_ack_err_wm,
            (unsigned long long)g_ack_err_admin);
  }

  g_stop = 1;
  pthread_join(t1, NULL);
  pthread_join(t2, NULL);
  pthread_join(t3, NULL);
  pthread_join(rx_wm, NULL);
  pthread_join(rx_admin, NULL);

  close(g_fd_wmediumd);
  close(g_fd_admin);
  fprintf(stderr, "done.\n");
  return 0;
}


