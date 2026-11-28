#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int main(int argc, char *argv[])
{
    int pause_s = (argc > 1) ? atoi(argv[1]) : 0;   /* pause d'observation (s) */

    pid_t ret = fork();
    if (ret == 0) {
        printf("Premier fils %d (ppid=%d)\n", getpid(), getppid());
        sleep(pause_s);
        return 0;
    }
    printf("Parent %d -> fils %d\n", getpid(), ret);

    pid_t ret2 = fork();

    if (ret > 0) {
        printf("Parent en attente...\n");
        sleep(pause_s);
        wait(NULL);
        wait(NULL);
    } else {
        printf("Second fils %d\n", getpid());
    }
    return 0;
}
