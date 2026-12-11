# ST5039CMD Lab 5 and Lab 6 Notes (Bablu Ray)

Student: Bablu Ray (250670, Batch E39B)
Lecturer: Rupak Rajbanshi
Date: 11 December 2026

## Lab 5 Summary
- `src/type1.c`: `void print_something(void)` -> `No arguments and No return!`
- `src/type2.c`: `int get_fixed_number(void)` -> `Got: 42`
- `src/type3.c`: `void print_sum(int a, int b)` -> `Sum is: 8`
- `src/type4.c`: `int add(int a, int b)` -> `Result: 8`
- `src/lab5_overview.c`: runs all four styles in one file

## Lab 6 Summary
![Fork and Wait Process Flow](assets/fork_wait_flow_diagram.png)

- `src/process_approach.c` forks 3 child processes (`10+5=15`, `50+25=75`, `100+200=300`) and waits with three `wait(NULL)` calls.
- 25-run order test on Linux: `1 -> 2 -> 3` (22 runs), `2 -> 1 -> 3` (3 runs), parent last (25/25 runs).
- `src/process_approach_checked.c` adds `fork() < 0` error checks, `fflush(stdout)`, `_exit(0)`, and `waitpid()`.
