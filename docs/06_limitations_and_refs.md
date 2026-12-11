# Limitations and References

## Limitations
- `process_approach.c` ignores `fork() < 0` errors and drops exit codes via `wait(NULL)`. Both are fixed in `src/process_approach_checked.c`.
- Because each child only runs one addition, most runs still finish in `1 -> 2 -> 3` order on an idle CPU. `src/fork_staggered.c` adds small delays to show reordering clearly.

## References
- Arpaci-Dusseau, R.H. & Arpaci-Dusseau, A.C. (2018) *Operating Systems: Three Easy Pieces*. https://pages.cs.wisc.edu/~remzi/OSTEP/
- GNU Project (2026) *Using the GNU Compiler Collection (GCC)*. https://gcc.gnu.org/onlinedocs/gcc.pdf
- Kernighan, B.W. & Ritchie, D.M. (1988) *The C Programming Language*, 2nd edn.
- Kerrisk, M. (2026) `fork(2)`: https://man7.org/linux/man-pages/man2/fork.2.html
- Kerrisk, M. (2026) `waitpid(2)`: https://man7.org/linux/man-pages/man2/waitpid.2.html
