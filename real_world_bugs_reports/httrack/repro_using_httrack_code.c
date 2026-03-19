/*
 * Reproducer that triggers the HTTrack mutex lazy-init race while *using*
 * HTTrack's implementation of hts_mutexlock()/hts_mutexrelease() compiled from:
 *   targets/httrack/src/htsthread.c
 *
 * This file intentionally does NOT include HTTrack headers to avoid requiring
 * the full autoconf include path setup in editors/linters. The actual buggy
 * implementation is still taken from HTTrack by compiling htsthread.c.
 *
 * Build:
 *   gcc -O2 -pthread \
 *     /home/ConCord/bug_reports/httrack/repro_using_httrack_code.c \
 *     /home/ConCord/targets/httrack/src/htsthread.c \
 *     -I/home/ConCord/targets/httrack/src -I/home/ConCord/targets/httrack \
 *     -o /tmp/httrack_mutex_lazy_init_repro
 *
 * Note: `targets/httrack/config.h` may need to be generated first via:
 *   (cd /home/ConCord/targets/httrack && ./configure)
 */

#include <pthread.h>
#include <sched.h>
#include <stdio.h>

/* Must match targets/httrack/src/htsthread.h on Linux. */
typedef struct htsmutex_s {
  pthread_mutex_t handle;
} htsmutex_s, *htsmutex;

#define HTSMUTEX_INIT NULL

/* Implemented in targets/httrack/src/htsthread.c */
void hts_mutexlock(htsmutex *mutex);
void hts_mutexrelease(htsmutex *mutex);

static htsmutex g_lock = HTSMUTEX_INIT;
static pthread_barrier_t g_bar;

static void *worker(void *arg) {
  (void)arg;
  pthread_barrier_wait(&g_bar);

  /* concurrent first lock on an uninitialized (NULL) htsmutex */
  for (int i = 0; i < 50000; i++) {
    hts_mutexlock(&g_lock);
    if ((i & 0xFF) == 0) {
      sched_yield();
    }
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

  /* If it didn't crash, it still doesn't prove correctness (race is timing-dependent). */
  puts("done (if you didn't see a crash, try running multiple times)");
  return 0;
}


