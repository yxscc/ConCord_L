# Patch Context: SYZBOT-a46d6abf9d56b136

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5c64576a77894a50be80be0024bed27171b55989

### Commit Message
```
[PATCH] ipvs: fix rtnl_lock lockups caused by start_sync_thread

syzkaller reports for wrong rtnl_lock usage in sync code [1] and [2]

We have 2 problems in start_sync_thread if error path is
taken, eg. on memory allocation error or failure to configure
sockets for mcast group or addr/port binding:

1. recursive locking: holding rtnl_lock while calling sock_release
which in turn calls again rtnl_lock in ip_mc_drop_socket to leave
the mcast group, as noticed by Florian Westphal. Additionally,
sock_release can not be called while holding sync_mutex (ABBA
deadlock).

2. task hung: holding rtnl_lock while calling kthread_stop to
stop the running kthreads. As the kthreads do the same to leave
the mcast group (sock_release -> ip_mc_drop_socket -> rtnl_lock)
they hang.

Fix the problems by calling rtnl_unlock early in the error path,
now sock_release is called after unlocking both mutexes.

Problem 3 (task hung reported by syzkaller [2]) is variant of
problem 2: use _trylock to prevent one user to call rtnl_lock and
then while waiting for sync_mutex to block kthreads that execute
sock_release when they are stopped by stop_sync_thread.

[1]
IPVS: stopping backup sync thread 4500 ...
WARNING: possible recursive locking detected
4.16.0-rc7+ #3 Not tainted
--------------------------------------------
syzkaller688027/4497 is trying to acquire lock:
  (rtnl_mutex){+.+.}, at: [<00000000bb14d7fb>] rtnl_lock+0x17/0x20
net/core/rtnetlink.c:74

but task is already holding lock:
IPVS: stopping backup sync thread 4495 ...
  (rtnl_mutex){+.+.}, at: [<00000000bb14d7fb>] rtnl_lock+0x17/0x20
net/core/rtnetlink.c:74

other info that might help us debug this:
  Possible unsafe locking scenario:

        CPU0
        ----
   lock(rtnl_mutex);
   lock(rtnl_mutex);

  *** DEADLOCK ***

  May be due to missing lock nesting notation

2 locks held by syzkaller688027/4497:
  #0:  (rtnl_mutex){+.+.}, at: [<00000000bb14d7fb>] rtnl_lock+0x17/0x20
net/core/rtnetlink.c:74
  #1:  (ipvs->sync_mutex){+.+.}
```

### File: `net/netfilter/ipvs/ip_vs_ctl.c`

**Changed lines:**
```diff
-			rtnl_lock();
-			mutex_lock(&ipvs->sync_mutex);
-			mutex_unlock(&ipvs->sync_mutex);
-			rtnl_unlock();
-	rtnl_lock();
-	mutex_lock(&ipvs->sync_mutex);
-	mutex_unlock(&ipvs->sync_mutex);
-	rtnl_unlock();
```

### File: `net/netfilter/ipvs/ip_vs_sync.c`

**Changed lines:**
```diff
+#include <linux/sched/signal.h>
-static int set_mcast_if(struct sock *sk, char *ifname)
+static int set_mcast_if(struct sock *sk, struct net_device *dev)
-	struct net_device *dev;
-	struct net *net = sock_net(sk);
-
-	dev = __dev_get_by_name(net, ifname);
-	if (!dev)
-		return -ENODEV;
-join_mcast_group(struct sock *sk, struct in_addr *addr, char *ifname)
+join_mcast_group(struct sock *sk, struct in_addr *addr, struct net_device *dev)
-	struct net *net = sock_net(sk);
-	struct net_device *dev;
-	dev = __dev_get_by_name(net, ifname);
-	if (!dev)
-		return -ENODEV;
-			     char *ifname)
+			     struct net_device *dev)
-	struct net *net = sock_net(sk);
-	struct net_device *dev;
-	dev = __dev_get_by_name(net, ifname);
-	if (!dev)
-		return -ENODEV;
-static int bind_mcastif_addr(struct socket *sock, char *ifname)
+static int bind_mcastif_addr(struct socket *sock, struct net_device *dev)
-	struct net *net = sock_net(sock->sk);
-	struct net_device *dev;
-	dev = __dev_get_by_name(net, ifname);
-	if (!dev)
-		return -ENODEV;
-
-		  ifname, &addr);
+		  dev->name, &addr);
-static struct socket *make_send_sock(struct netns_ipvs *ipvs, int id)
+static int make_send_sock(struct netns_ipvs *ipvs, int id,
+			  struct net_device *dev, struct socket **sock_ret)
-		return ERR_PTR(result);
+		goto error;
-	result = set_mcast_if(sock->sk, ipvs->mcfg.mcast_ifn);
+	*sock_ret = sock;
+	result = set_mcast_if(sock->sk, dev);
-		result = bind_mcastif_addr(sock, ipvs->mcfg.mcast_ifn);
+		result = bind_mcastif_addr(sock, dev);
-	return sock;
+	return 0;
-	sock_release(sock);
-	return ERR_PTR(result);
+	return result;
-static struct socket *make_receive_sock(struct netns_ipvs *ipvs, int id,
-					int ifindex)
... (truncated)
```
