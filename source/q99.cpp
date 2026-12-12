#include <iostream>
using namespace std;

template <class T>
T Func(T& var_x, T& var_y)
{
    cout << "1";
    return (var_x > var_y) ? var_x : var_y;
}

template <>
int Func<int>(int& var_x, int& var_y)
{
    cout << "2"; 
    return (var_x > var_y) ? var_x : var_y; 
}

int main()
{
    int var_x = 10, var_y = 20;

    cout << Func<int>(var_x, var_y);

    return 0;
}
