#include <iostream>
#include <string>
using namespace std;

class Base
{
    public:
        virtual Base();
};

Base::Base()
{
    cout << "Base";
}

class Derived : public Base
{
    public:
        Base();
};

Derived::Base()
{
    cout << "Derived";
}

int main()
{
    Base obj;
    return 0;
}
