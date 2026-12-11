# `fork()` and `wait()` Basics (Lab 6)

- Calling `fork()` clones the current process using copy-on-write memory pages.
- Return value of `fork()`:
  - `0` inside the child process
  - Child PID (positive) inside the parent process
  - `-1` if process creation fails
- Each child exits right inside its `if (pid == 0)` branch with `return 0;` so it does not fall into later `fork()` calls and spawn extra clones (keeps total count at 4 instead of 8).
- Calling `wait(NULL)` three times stops the parent from exiting early and reaps all three child entries from the process table.
