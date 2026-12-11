#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

static void run_child_sum(int a, int b, int id) {
    printf("[Child %d | PID %d] %d + %d = %d\n", id, getpid(), a, b, a + b);
    fflush(stdout);
}

int main(void) {
    int inputs[3][2] = {{10, 5}, {50, 25}, {100, 200}};
    pid_t children[3];

    printf("[Parent | PID %d] Starting 3 worker children...\n\n", getpid());
    fflush(stdout);

    for (int i = 0; i < 3; i++) {
        children[i] = fork();
        if (children[i] < 0) {
            perror("fork");
            return 1;
        }
        if (children[i] == 0) {
            run_child_sum(inputs[i][0], inputs[i][1], i + 1);
            _exit(0);
        }
    }

    for (int i = 0; i < 3; i++) {
        int st = 0;
        pid_t w = waitpid(children[i], &st, 0);
        if (w > 0 && WIFEXITED(st)) {
            printf("[Parent] Collected child %d (PID %d), exit=%d\n", i + 1, w, WEXITSTATUS(st));
        }
    }
    printf("\n[Parent] Done.\n");
    return 0;
}
