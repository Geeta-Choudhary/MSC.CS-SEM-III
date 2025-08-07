#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

void encryptFile(FILE *src, FILE *dest, int key) {
    char ch;
    while ((ch = fgetc(src)) != EOF) {
        if (isupper(ch)) {
            ch = ((ch - 'A' + key) % 26) + 'A';
        } else if (islower(ch)) {
            ch = ((ch - 'a' + key) % 26) + 'a';
        } else if (isdigit(ch)) {
            ch = ((ch - '0' + key) % 10) + '0';
        }
        fputc(ch, dest);
    }
}

int main() {
    char source[100], dest[100];
    FILE *srcFile, *destFile;
    int key;

    // Get filenames
    printf("Enter source file name: ");
    scanf("%s", source);
    printf("Enter destination file name: ");
    scanf("%s", dest);
    
    // Get encryption key
    printf("Enter encryption key (positive integer): ");
    scanf("%d", &key);

    // Try opening source file
    srcFile = fopen(source, "r");

    if (srcFile == NULL) {
        printf("Source file does not exist. Creating new file...\n");
        srcFile = fopen(source, "w");

        if (srcFile == NULL) {
            printf("Failed to create source file.\n");
            return 1;
        }

        printf("Enter content to be written in the new source file:\n");
        getchar(); // consume newline
        char content[1000];
        fgets(content, sizeof(content), stdin);
        fputs(content, srcFile);
        fclose(srcFile);

        // Re-open for reading
        srcFile = fopen(source, "r");
    }

    // Check if destination file exists
    destFile = fopen(dest, "r");
    if (destFile != NULL) {
        fclose(destFile);
        char choice;
        printf("Destination file already exists. Overwrite? (y/n): ");
        scanf(" %c", &choice);
        if (choice != 'y' && choice != 'Y') {
            printf("Aborting...\n");
            fclose(srcFile);
            return 0;
        }
    }

    // Open destination for writing
    destFile = fopen(dest, "w");
    if (destFile == NULL) {
        printf("Failed to open destination file.\n");
        fclose(srcFile);
        return 1;
    }

    // Encrypt and write
    encryptFile(srcFile, destFile, key);
    printf("Encryption complete. Data saved to %s\n", dest);

    fclose(srcFile);
    fclose(destFile);
    return 0;
}
