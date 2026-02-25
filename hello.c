#include <stdio.h>
#include <string.h>
#include <stdlib.h>

char *readline(FILE* fp){
	int count = 0;
	int buflen = 20;
	char *buf = malloc(buflen * sizeof(char));
	int c = 0;
	while (c != -1 || c != 10) {
		if (count == buflen) {
			buflen *= 2;
			char *temp = realloc(buf, buflen * sizeof(char));
			if (temp == NULL) {
				printf("Error Occured!\n");
			} else {
				buf = temp;
			}
		}
		c = fgetc(fp);
		buf[count++] = c;
	}
	buf[count-1] = '\0';
	return buf;
}

int main(void) {
    FILE *fp;
	fp = fopen("another.txt", "r");
	printf("%s\n",readline(fp));
}