#include <iostream>
using namespace std;
typedef void(*Func) (int);
int Func1(int = 10, int = 20);
void Func2(int var_x)
{
    cout << Func1(var_x) << endl;
}
int main()
{
    Func p = Func2;
    (*p)(30);
    return 0;
}
int Func1(int var_x, int var_y)
{
    return(var_x + var_y % 20);
}
