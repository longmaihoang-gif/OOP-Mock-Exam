#include <iostream>
using namespace std;

class Base
{
    int x;
public:
    Base(int = 1);
    friend ostream& operator<<(Base&, ostream &);
};

Base::Base(int x) : x(x)
{ }

ostream& operator<<(Base& obj, ostream &o)
{
    o << obj.x;
    return o;
}

int main()
{
    Base obj(2);
    obj << cout;
    return 0;
}
