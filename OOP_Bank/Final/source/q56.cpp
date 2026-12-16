#include <iostream>
using namespace std;

class Base
{
public:
    void show();
};

void Base::show()
{
    cout << "B";
}

class Derived : public Base
{
public:
    int x;
    void show();
    Derived();
};

void Derived::show()
{
    cout << "D";
}

Derived::Derived() : x(10)
{
}

int main(void)
{
    Base *bp, b;
    Derived d;
    bp = &d;
    bp->show();
    cout << bp->x;
    return 0;
}
