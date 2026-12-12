#include <iostream>
#include <string>
using namespace std;

int main()
{
    double var_x = 10, var_y = 5, Res;
    char ope;
    try
    {
        if (ope != '+' && ope != '-' && ope != '*' && ope != '/')
            throw ope;
        switch (ope)
        {
        case '+':
            Res = var_x + var_y;
            break;
        case '-':
            Res = var_x - var_y;
            break;
        case '*':
            Res = var_x * var_y;
            break;
        case '/':
            Res = var_x / var_y;
            break;
        }
        cout << Res;
    }
    catch (const char e)
    {
        cout << "Error!";
    }
    return 0;
}
