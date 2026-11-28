#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <semaphore.h>
#include <sys/mman.h>
#include <sys/wait.h>

typedef struct { long compteur; sem_t verrou; } shm_t;   /* tout en mémoire PARTAGÉE */

int main(int argc, char *argv[])
{
    long N = (argc > 1) ? atol(argv[1]) : 10;
    shm_t *s = mmap(NULL, sizeof(shm_t), PROT_READ | PROT_WRITE,
                    MAP_SHARED | MAP_ANONYMOUS, -1, 0);
    s->compteur = 0;
    sem_init(&s->verrou, 1, 1);          /* pshared = 1, valeur initiale = 1 */

    for (int i = 0; i < 2; i++) {
        if (fork() == 0) {
            for (long k = 0; k < N; k++) {
                sem_wait(&s->verrou);    /* entrée en section critique */
                long tmp = s->compteur;
                tmp = tmp + 1;
                s->compteur = tmp;
                sem_post(&s->verrou);    /* sortie de section critique */
            }
            exit(0);
        }
    }
    wait(NULL);
    wait(NULL);
    printf("Attendu : %ld | Obtenu : %ld | Perdus : %ld\n",
           2 * N, s->compteur, 2 * N - s->compteur);
    return 0;
}
