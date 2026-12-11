#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <time.h>
#include <unistd.h>
#include <sys/wait.h>

static void pause_ms(long ms) {
    struct timespec ts = { ms / 1000, (ms % 1000) * 1000000L };
    nanosleep(&ts, NULL);
}

int main(void) {
    long wait_ms[3] = {25, 4, 14};
    int nums[3][2] = {{10, 5}, {50, 25}, {100, 200}};

    printf("Spawning staggered children...\n");
    fflush(stdout);

    for (int i = 0; i < 3; i++) {
        pid_t p = fork();
        if (p < 0) {
            perror("fork");
            return 1;
        }
        if (p == 0) {
            pause_ms(wait_ms[i]);
            printf("Child %d finished (%ldms): %d + %d = %d\n",
                   i + 1, wait_ms[i], nums[i][0], nums[i][1], nums[i][0] + nums[i][1]);
            fflush(stdout);
            _exit(0);
        }
    }

    for (int i = 0; i < 3; i++) {
        wait(NULL);
    }
    printf("Parent finished last.\n");
    return 0;
}
