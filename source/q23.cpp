#include <iostream>
using namespace std;

class Base
{
    int x;
public:
    Base(int);
    const Base operator+(const Base&) const;
    Base& operator+=(const Base&);
    friend ostream& operator<<(ostream&, const Base&);
};

Base::Base(int x) : x(x)
{ }

const Base Base::operator+(const Base& obj) const
{
    return Base(this->x + obj.x);
}

Base& Base::operator+=(const Base& obj)
{
    this->x += obj.x;
    return *this;
}

ostream& operator<<(ostream& o, const Base& obj)
{
    o << obj.x;
    return o;
}

int main()
{
    int x = 1, y = 2, z = 3;
    z += x + y;
    Base obj1(x), obj2(y), obj3(z);
    obj3 += obj1 + obj2;
    cout << obj1 << obj2 << obj3;
    return 0;
}
