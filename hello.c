#include <stdio.h>
#include <string.h>

struct car{
        char *name;
        float price;
        int speed;
};

int my_strlen(char *s){
        int count = 0;
        while (s[count] != '\0')
                count++;
        return count;
}

int main(void){
        char s[] = "Hello World";
        char t[100];
        printf("%d\n", my_strlen(s));
        strcpy(t, s);
        t[0] = 'z';
        printf("%s", s);
        printf("%s", t);
        struct car saturn = {"Saturn", 16000.99, 175};
        struct car hello = {.speed = 175, .name = "HELLO", .price = 1234.99};
}