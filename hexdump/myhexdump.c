#include <stdio.h>
#include <stdlib.h>

void print_ascii(char *sbuffer, int len)
{
  printf(" |");
  for (int i=0; i<len; i++)
  {
    if (sbuffer[i] < 0x20 || sbuffer[i] >= 0x7E) // Replace special char with .
    {
      printf(".");
    }
    else
    {
      printf("%c", sbuffer[i]);
    }
  }
  printf("|");
}

int main()
{
  int c;
  int mem_adr = 0;
  char *sbuffer = (char *) calloc(0x10, sizeof(char));

  while ((c = getchar()) != EOF)
  {
    sbuffer[mem_adr % 0x10] = c;
    if (mem_adr % 0x10 == 0x0)
    {
      printf("%08x  ", mem_adr);
    }
    if (mem_adr % 0x8 == 0x0)
    {
      printf(" ");
    }
    printf("%02x ", c);

    mem_adr++;

    if (mem_adr % 0x10 == 0x0)  // Last memory address in a row
    {
      print_ascii(sbuffer, 0x10);
      printf("\n");
    }
  }
  if (mem_adr % 0x10 != 0x0){
    printf("%*s", 3*(0x10 - (mem_adr % 0x10))+1, " ");
    print_ascii(sbuffer, (mem_adr % 0x10));

  }
  printf("\n%08x", mem_adr);
  printf("\n");
}
