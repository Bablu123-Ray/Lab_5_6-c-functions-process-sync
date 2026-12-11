# Summary: Lab 5 and Lab 6 - C Functions, `fork()` and `wait()`

Module: ST5039CMD Programming and Operating Systems
Student: Bablu Ray (250670, Batch E39B)
Lecturer: Rupak Rajbanshi
Date: 11 December 2026

## Programs Covered

| File | Category / Calls | Output |
|---|---|---|
| `src/type1.c` | No args, no return | `No arguments and No return!` |
| `src/type2.c` | No args, int return | `Got: 42` |
| `src/type3.c` | Args, no return | `Sum is: 8` |
| `src/type4.c` | Args, int return | `Result: 8` |
| `src/process_approach.c` | `fork()` x 3, `wait(NULL)` x 3 | 3 child sums + parent exits last (25/25) |
| `src/process_approach_checked.c` | `fork()`, `fflush()`, `waitpid()` | Prints each child PID and exit code safely |

## 25-Run Order Result
- `1 -> 2 -> 3`: 22 runs
- `2 -> 1 -> 3`: 3 runs
- Parent printed last: 25/25 runs

## Takeaway
Type 4 functions are best for reusable logic, while `fork()` paired with `wait()` / `waitpid()` lets child processes work in parallel without leaving zombie processes behind.
