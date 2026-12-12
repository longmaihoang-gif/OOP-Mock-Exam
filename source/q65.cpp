#include <iostream>
using namespace std;

void Func_Empty() throw()
{
    cout << "1";
}

void Func_Type() throw(int)
{
    cout << "2";
    throw(1);
}

int main()
{
    try
    {
        Func_Empty();
        Func_Type();
    }
    catch (int)
    {
        cout << "3";
    }
    return 0;
}
