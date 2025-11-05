/*
 * 简单的并发测试程序
 * 包含线程创建、互斥锁和共享变量
 */

#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

// 共享变量
int shared_counter = 0;
pthread_mutex_t counter_mutex;

// 线程函数
void* thread_function(void* arg) {
    int thread_id = *(int*)arg;
    
    // 加锁访问共享变量
    pthread_mutex_lock(&counter_mutex);
    shared_counter++;
    printf("Thread %d: counter = %d\n", thread_id, shared_counter);
    pthread_mutex_unlock(&counter_mutex);
    
    return NULL;
}

int main() {
    pthread_t threads[3];
    int thread_ids[3];
    
    // 初始化互斥锁
    pthread_mutex_init(&counter_mutex, NULL);
    
    // 创建线程
    for (int i = 0; i < 3; i++) {
        thread_ids[i] = i;
        pthread_create(&threads[i], NULL, thread_function, &thread_ids[i]);
    }
    
    // 等待线程结束
    for (int i = 0; i < 3; i++) {
        pthread_join(threads[i], NULL);
    }
    
    // 销毁互斥锁
    pthread_mutex_destroy(&counter_mutex);
    
    printf("Final counter value: %d\n", shared_counter);
    
    return 0;
}

