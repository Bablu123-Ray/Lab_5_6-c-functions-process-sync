# x86-64 Registers for Function Calls

| Purpose | Register | Lab 5 Example |
|---|---|---|
| First int argument | `%edi` / `%rdi` | `a = 5` in `add(5, 3)` |
| Second int argument | `%esi` / `%rsi` | `b = 3` in `add(5, 3)` |
| Return value | `%eax` / `%rax` | `42` in `get_fixed_number()`, `8` in `add()` |

Run `gcc -S -O0 src/type4.c -o -` to inspect the generated assembly yourself.
