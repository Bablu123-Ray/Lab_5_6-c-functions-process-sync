#include <stdio.h>

static void show_heading(void) {
    printf("Lab 5: C Function Categories (Bablu Ray)\n");
}

static int sample_value(void) {
    return 42;
}

static void show_total(int x, int y) {
    printf("Type 3 output -> %d + %d = %d\n", x, y, x + y);
}

static int calc_total(int x, int y) {
    return x + y;
}

int main(void) {
    show_heading();
    printf("Type 1 ran without arguments or return value.\n");
    printf("Type 2 returned %d.\n", sample_value());
    show_total(5, 3);
    printf("Type 4 returned %d.\n", calc_total(5, 3));
    return 0;
}
