#include <iostream>
using namespace std;

template<class T, class U>
T Func(T var_x, T var_y, U var_z)
{
    if (var_z == '+' || var_z)
    {
        return var_x + var_y;
    }
    else if (var_z == '-' || !var_z)
    {
        return var_x - var_y;
    }
    return 0;
}

int main()
{
    cout << Func(10, 5, '+') << Func(20, 8, 0);
    return 0;
}
