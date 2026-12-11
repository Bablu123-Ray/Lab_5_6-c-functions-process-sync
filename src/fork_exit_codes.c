#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void) {
    int statuses[3] = {0, 3, 0};
    pid_t pids[3];

    for (int i = 0; i < 3; i++) {
        fflush(stdout);
        pids[i] = fork();
        if (pids[i] < 0) {
            perror("fork");
            return 1;
        }
        if (pids[i] == 0) {
            printf("Child %d returning status %d\n", i + 1, statuses[i]);
            _exit(statuses[i]);
        }
    }

    for (int i = 0; i < 3; i++) {
        int st = 0;
        waitpid(pids[i], &st, 0);
        if (WIFEXITED(st)) {
            printf("Parent saw child %d exit code: %d\n", i + 1, WEXITSTATUS(st));
        }
    }
    return 0;
}
