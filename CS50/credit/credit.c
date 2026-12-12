#include <cs50.h>
#include <stdio.h>

int computation(long number);
int luhnCheck(long cardNumber, int length);
string assignName(long num, int count);

int main(void)
{
    long nbr;
    do
    {
        nbr = get_long("Number: ");
    }
    while (nbr < 0);
    int length = computation(nbr);
    int isValid = luhnCheck(nbr, length);
    if ((isValid % 10) == 0)
    {
        string name_card = assignName(nbr, length);
        printf("%s", name_card);
    }
    else
    {
        printf("INVALID\n");
    }
}

int computation(long number)
{
    long copy = number;
    int count = 0;
    do
    {
        count++;
        copy = copy / 10;
    }
    while (copy != 0);
    return count;
}

string assignName(long num, int count)
{
    long copy = num;
    int saved = count;
    while (saved != 2)
    {
        copy = copy / 10;
        saved--;
    }
    if ((copy == 34 && count == 15) || (copy == 37 && count == 15))
    {
        return "AMEX\n";
    }
    if ((copy == 51 && count == 16) || (copy == 52 && count == 16) || (copy == 53 && count == 16) || (copy == 54 && count == 16) || (copy == 55 && count == 16))
    {
        return "MASTERCARD\n";
    }
    copy = copy / 10;
    if ((copy == 4 && count == 13) || (copy == 4 && count == 16))
    {
        return "VISA\n";
    }
    else
    {
        return "INVALID\n";
    }
}

int luhnCheck(long cardNumber, int length)
{
    int count = length;
    long start = cardNumber;
    long position_1 = 0;
    long position_2 = 0;
    int separation = 0;
    while(start != 0)
    {
        position_1 += start % 10;
        start = start / 10;
        separation = (start % 10) * 2;
        while(separation != 0)
        {
            position_2 += separation % 10;
            separation = separation / 10;
        }
        start = start / 10;
    }
    long somme = position_2 + position_1;
    return somme;

}
