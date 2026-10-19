#include <iostream>
using namespace std;

class Base
{
    double R, I;
public:
    Base();
    Base operator()(double, double);
    Base operator()(double);
    friend ostream& operator<<(ostream&, const Base&);
};

Base::Base() : R(0), I(0)
{ }

Base Base::operator()(double R, double I)
{
    this->R += R;
    this->I += I;
    return *this;
}

Base Base::operator()(double R)
{
    this->R += R;
    return *this;
}

ostream& operator<<(ostream& o, const Base& obj)
{
    o << "Base (" << obj.R << ", " << obj.I << ").";
    return o;
}

int main()
{
    Base obj1, obj2;
    obj2 = obj1(3.2, 5.3);
    obj1(6.5, 2.7);
    obj2(1.9);
    cout << obj1 << obj2;
    return 0;
}
