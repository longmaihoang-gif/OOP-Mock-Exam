#include <iostream>
using namespace std;

template <class T>
void Func(T var_x)
{
    cout << var_x;
}

int main()
{
    Func(100);
    return 0;
}
