# Lab 5 and Lab 6 Report: C Functions, `fork()` and `wait()`

Module: ST5039CMD Programming and Operating Systems
Student: Bablu Ray (250670, Batch E39B)
Lecturer: Rupak Rajbanshi
Date: 11 December 2026
Files: [README.md](README.md) | [Lab_5_6_Report_Bablu_Ray.pdf](Lab_5_6_Report_Bablu_Ray.pdf) | [Lab_5_6_Documentation.html](Lab_5_6_Documentation.html)

## 1. Objective
Test all four C function categories in Lab 5, then combine a helper function with POSIX `fork()` and `wait()` in Lab 6 to observe isolated parallel processes and CPU scheduling order.

## 2. Observations
- **Lab 5 (`type1.c` to `type4.c`)**: Verified every combination of arguments and return values. Type 4 (`int add(int a, int b)`) returns the value to `main()` cleanly instead of printing inside the callee.
- **Lab 6 (`process_approach.c`)**: Three children run `calculate_sum()` separately and exit immediately so later `fork()` calls are not repeated. Over 25 Linux runs, `1 -> 2 -> 3` occurred 22 times and `2 -> 1 -> 3` occurred 3 times. The parent waited until all three children finished in 25/25 runs.
- **Extra checks**: `process_approach_checked.c` adds `fork() < 0` handling, `fflush(stdout)`, `_exit(0)`, and `waitpid()`. `fork_exit_codes.c` tests reading non-zero child status codes, and `fork_staggered.c` adds delays to show out-of-order completion.

## 3. Conclusion
Both labs show how clean C function signatures extend naturally to multi-process programs coordinated safely with `fork()` and `wait()`.
