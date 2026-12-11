# Lab 5 and Lab 6 Questions and Observations

## Lab 5 Technical Summary
- `void` return type means no value goes back to the caller.
- `(void)` parameter list enforces zero arguments at compile time.
- Under Linux x86-64 System V ABI, the first two integer arguments pass in `%edi` and `%esi`, and integer return values come back in `%eax/%rax`.
- `return` exits the function right away and restores the caller's stack frame.

## Lab 6 Output Reordering
**Question:** Do Child 1, Child 2, and Child 3 always finish in `1 -> 2 -> 3` order?

**Answer:** No. After `fork()`, each child enters the OS ready queue and runs according to the CPU scheduler. In my 25-run test on Linux (`07_lab6_25_runs.png`):
- `1 -> 2 -> 3`: 22 runs
- `2 -> 1 -> 3`: 3 runs
- Parent printed its exit message last in 25/25 runs because of the three `wait(NULL)` calls.
