#include <iostream>
using namespace std;

class Base
{
public:
    Base();
    ~Base();
};

Base::Base()
{
    cout << "1";
}

Base::~Base()
{
    cout << "2";
}

class Derived : public Base
{
public:
    Derived();
    ~Derived();
};

Derived::Derived()
{
    cout << "3";
}

Derived::~Derived()
{
    cout << "4";
}

int main()
{
    Derived obj;
    return 0;
}
