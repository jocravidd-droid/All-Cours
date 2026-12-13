#include <cs50.h>
#include <stdio.h>

void view_bloc(int n);

// trigger a visual effect
int main(void)
{
    int height;
    while (true)
    {
        height = get_int("Height: ");
        if (height <= 0 || height > 8)
        {
            printf("The only numbers accepted are those between 1 and 8\n");
            continue;
        }
        else
        {
            break;
        }
    }
    view_bloc(height);
}

// creating a Minecraft block
void view_bloc(int n)
{
    int line = 0;
    int save_iter = 0;
    for (int i = n; i > 0; i--)
    {
        line++;
        // add space
        for (int space = save_iter; space < (n - 1); space++)
        {
            printf(" ");
        }
        save_iter++;
        for (int j = 0; j < line; j++)
        {
            printf("#");
        }
        printf("  ");
        for (int k = 0; k < line; k++)
        {
            printf("#");
        }
        printf("\n");
    }
}
