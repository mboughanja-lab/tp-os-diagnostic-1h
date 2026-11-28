#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/mman.h>
#include <sys/wait.h>

int main(int argc, char *argv[])
{
    long N = (argc > 1) ? atol(argv[1]) : 10;

    /* Mémoire partagée entre le père et les deux fils */
    long *compteur = mmap(NULL, sizeof(long), PROT_READ | PROT_WRITE,
                          MAP_SHARED | MAP_ANONYMOUS, -1, 0);
    *compteur = 0;

    for (int i = 0; i < 2; i++) {
        if (fork() == 0) {
            for (long k = 0; k < N; k++) {
                long tmp = *compteur;     /* 1. lecture  */
                tmp = tmp + 1;            /* 2. calcul   */
                *compteur = tmp;          /* 3. écriture */
            }
            exit(0);
        }
    }
    wait(NULL);
    wait(NULL);

    printf("Attendu : %ld | Obtenu : %ld | Perdus : %ld\n",
           2 * N, *compteur, 2 * N - *compteur);
    return 0;
}
