#include <iostream>
using namespace std;

class Base
{
    int x;
public:
    Base(int = 1);
    int operator,(int);
    friend int operator,(Base&, int);
};

Base::Base(int x) : x(x)
{ }

int operator,(Base& o, int x)
{
    return x;
}

int main()
{
    Base obj;
    int x = 2;
    cout << (obj, x);
    return 0;
}
