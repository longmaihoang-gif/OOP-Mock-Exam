#include <iostream>
using namespace std;

class Base
{
    double x;
public:
    Base(double = 0.0);
    operator double();
    operator int();
};

Base::Base(double x) : x(x)
{ }

Base::operator double()
{
    return this->x;
}

Base::operator int()
{
    return int(this->x);
}

int main()
{
    Base obj1(9.7), obj2(2.6);
    double x = double(obj1);
    int y = int(obj2);
    cout << x << y;
    return 0;
}
