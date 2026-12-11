# Lab 5 and Lab 6: C Functions, `fork()` and `wait()`

Module: ST5039CMD Programming and Operating Systems
Student: Bablu Ray (250670, Batch E39B)
Lecturer: Rupak Rajbanshi
Date: 11 December 2026

This repo contains my C programs, GCC terminal outputs, flow diagram, and notes for Lab 5 (four C function types) and Lab 6 (parallel child processes with `fork()` and `wait()`).

## Files and Reports
- PDF report: [Lab_5_6_Report_Bablu_Ray.pdf](Lab_5_6_Report_Bablu_Ray.pdf)
- HTML report: [Lab_5_6_Documentation.html](Lab_5_6_Documentation.html)
- Summary: [SUMMARY.md](SUMMARY.md)
- Full report notes: [REPORT.md](REPORT.md)

## Quick Summary

| File | What It Demonstrates | Output / Result |
|---|---|---|
| `src/type1.c` | No arguments, no return | `No arguments and No return!` |
| `src/type2.c` | No arguments, with return | `Got: 42` |
| `src/type3.c` | With arguments, no return | `Sum is: 8` |
| `src/type4.c` | With arguments, with return | `Result: 8` |
| `src/lab5_overview.c` | All 4 types in one runner | Prints all 4 cases |
| `src/process_approach.c` | 3x `fork()` and 3x `wait(NULL)` | 3 sums + parent last (25/25) |
| `src/process_approach_checked.c` | `fork()` checks, `fflush()`, `waitpid()` | Reports each child PID and exit code |
| `src/fork_exit_codes.c` | Non-zero child exit codes | Reads exit status via `WEXITSTATUS` |
| `src/fork_staggered.c` | Staggered delays (`25ms`, `4ms`, `14ms`) | Shows out-of-order completion |

## Flow Diagram (Lab 6)

![Fork and Wait Process Flow](assets/fork_wait_flow_diagram.png)

## Terminal Outputs

### Type 1 (`src/type1.c`)
![Lab 5 Type 1](assets/screenshots/raw/01_lab5_type1.png)

### Type 2 (`src/type2.c`)
![Lab 5 Type 2](assets/screenshots/raw/02_lab5_type2.png)

### Type 3 (`src/type3.c`)
![Lab 5 Type 3](assets/screenshots/raw/03_lab5_type3.png)

### Type 4 (`src/type4.c`)
![Lab 5 Type 4](assets/screenshots/raw/04_lab5_type4.png)

### Lab 6 (`src/process_approach.c`)
![Lab 6 process_approach](assets/screenshots/raw/05_lab6_process_approach.png)

### Lab 6 Safer Version (`src/process_approach_checked.c`)
![Lab 6 process_approach_checked](assets/screenshots/raw/06_lab6_process_approach_checked.png)

### Lab 6 25-Run Order Check
![Lab 6 25-Run Check](assets/screenshots/raw/07_lab6_25_runs.png)

Over 25 runs on Linux: `1 -> 2 -> 3` happened 22 times and `2 -> 1 -> 3` happened 3 times. The parent printed last in 25/25 runs.

## How to Build and Run

```bash
make all
make run
make check_order
make clean
```

Helper scripts:

```bash
chmod +x scripts/run_all.sh scripts/repeat_runs.sh scripts/zombie_check.sh
./scripts/run_all.sh
./scripts/repeat_runs.sh 25
./scripts/zombie_check.sh
```

## Notes
- [docs/01_function_types.md](docs/01_function_types.md)
- [docs/02_fork_and_wait.md](docs/02_fork_and_wait.md)
- [docs/03_questions_and_answers.md](docs/03_questions_and_answers.md)
- [docs/04_stdout_buffering.md](docs/04_stdout_buffering.md)
- [docs/05_register_passing.md](docs/05_register_passing.md)
- [docs/06_limitations_and_refs.md](docs/06_limitations_and_refs.md)

## License
MIT License. See [LICENSE](LICENSE).
