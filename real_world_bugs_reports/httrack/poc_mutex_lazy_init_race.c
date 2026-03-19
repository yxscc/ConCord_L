/*
 * 复现目标：
 * 证明“lazy-init 的互斥锁封装”在并发首次访问时可能失效：不同线程可能锁住不同底层 mutex，
 * 从而并发进入本应互斥的临界区。
 *
 * 该 PoC 直接复刻 HTTrack `hts_mutexlock()` / `hts_mutexinit()` 的关键逻辑（见 targets/httrack/src/htsthread.c）。
 *
 * 编译：
 *   gcc -O2 -pthread poc_mutex_lazy_init_race.c -o /tmp/httrack_mutex_race_poc
 *
 * 运行：
 *   /tmp/httrack_mutex_race_poc
 */

#define _GNU_SOURCE
#include <pthread.h>
#include <sched.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct htsmutex_s {
  pthread_mutex_t handle;
} htsmutex_s, *htsmutex;

#define HTSMUTEX_INIT NULL

static void hts_mutexinit(htsmutex *mutex) {
  htsmutex_s *smutex = (htsmutex_s *)malloc(sizeof(htsmutex_s));
  if (!smutex) {
    perror("malloc");
    abort();
  }
  pthread_mutex_init(&smutex->handle, 0);
  *mutex = smutex;
}

static void hts_mutexlock(htsmutex *mutex) {
  if (*mutex == HTSMUTEX_INIT) { /* must be initialized */
    hts_mutexinit(mutex);
  }
  pthread_mutex_lock(&(*mutex)->handle);
}

static void hts_mutexrelease(htsmutex *mutex) {
  pthread_mutex_unlock(&(*mutex)->handle);
}

static void hts_mutexfree(htsmutex *mutex) {
  if (mutex && *mutex) {
    pthread_mutex_destroy(&(*mutex)->handle);
    free(*mutex);
    *mutex = NULL;
  }
}

static htsmutex g_lock = HTSMUTEX_INIT;
static pthread_barrier_t g_bar;

static volatile int g_in_cs = 0;
static volatile int g_violations = 0;

static void *worker(void *arg) {
  (void)arg;
  pthread_barrier_wait(&g_bar);

  /* 关键：所有线程几乎同时对同一个未初始化的“逻辑锁”调用 lock */
  for (int i = 0; i < 50000; i++) {
    hts_mutexlock(&g_lock);

    int v = __atomic_add_fetch(&g_in_cs, 1, __ATOMIC_SEQ_CST);
    if (v > 1) {
      __atomic_add_fetch(&g_violations, 1, __ATOMIC_SEQ_CST);
    }

    /* 放大竞态窗口 */
    if ((i & 0xFF) == 0) {
      sched_yield();
    }

    __atomic_sub_fetch(&g_in_cs, 1, __ATOMIC_SEQ_CST);
    hts_mutexrelease(&g_lock);
  }

  return NULL;
}

int main(void) {
  const int n = 64;
  pthread_t th[n];

  if (pthread_barrier_init(&g_bar, NULL, (unsigned)n) != 0) {
    perror("pthread_barrier_init");
    return 2;
  }

  for (int i = 0; i < n; i++) {
    if (pthread_create(&th[i], NULL, worker, NULL) != 0) {
      perror("pthread_create");
      return 2;
    }
  }

  for (int i = 0; i < n; i++) {
    pthread_join(th[i], NULL);
  }

  printf("violations=%d (expected >0 to prove lock semantic break)\n", (int)g_violations);

  hts_mutexfree(&g_lock);
  pthread_barrier_destroy(&g_bar);
  return 0;
}










