# Why Output Can Duplicate Across `fork()`

When stdout is connected to a terminal, it flushes on every newline. When output is piped or redirected, stdout becomes block-buffered. Printing before `fork()` without `fflush(stdout)` leaves that text in the buffer, so children copy it and print it again.

Fix used in `src/process_approach_checked.c`:
1. Call `fflush(stdout)` before `fork()`.
2. Exit child processes with `_exit(0)`.
