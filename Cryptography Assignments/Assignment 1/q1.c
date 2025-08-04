#include <stdio.h>
#include <string.h>

int main() {
    char str[] = "Hello World";
    int len = strlen(str);

    printf("Original String: %s\n", str);

    // XOR with 0
    printf("\nAfter XOR with 0:\n");
    for(int i = 0; i < len; i++) {
        char result = str[i] ^ 0;
        printf("%c", result);  // same as original
    }

    // XOR with 1
    printf("\n\nAfter XOR with 1:\n");
    for(int i = 0; i < len; i++) {
        char result = str[i] ^ 1;
        printf("%c", result);  // will show slightly altered characters
    }

    printf("\n");
    return 0;
}
