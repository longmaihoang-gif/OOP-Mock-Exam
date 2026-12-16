#include <iostream>
using namespace std;

double Func(int var_x, int var_y)
{
    if (var_y == 0)
    {
        throw "Error!";
    }
    return (var_x / var_y);
}

int main()
{
    int var_x = 50;
    int var_y = 0;
    double var_z = 0;
    try
    {
        var_z = Func(var_x, var_y);
        cout << var_z;
    }
    catch (const char* e)
    {
        cout << e;
    }
    return 0;
}
