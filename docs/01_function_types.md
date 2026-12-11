# Four C Function Types (Lab 5)

Functions in C can be grouped by whether they take arguments and whether they return a value:

| Type | Example Signature | Input Args | Returns Value | Typical Use |
|---|---|---|---|---|
| Type 1 | `void print_something(void)` | No | No | Printing fixed lines or menus |
| Type 2 | `int get_fixed_number(void)` | No | Yes (`int`) | Supplying a constant or default value |
| Type 3 | `void print_sum(int a, int b)` | Yes | No | Taking data and displaying it directly |
| Type 4 | `int add(int a, int b)` | Yes | Yes (`int`) | Returning results for further use |

Notes:
- Writing `(void)` tells GCC that zero arguments are expected.
- Arguments are passed by value, so changes inside the callee do not alter the caller's variables.
- Type 4 separates computation from `printf()`, making it the easiest to reuse.
