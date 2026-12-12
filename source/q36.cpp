#include<iostream>
using namespace std;
class Base
{
public:
    virtual void show();
};
void Base::show()
{
    cout << "B";
}
class Derived : public Base
{
public:
    void show();
};
void Derived::show()
{
    cout << "D";
}
int main(void)
{
    Base *bp = new Derived;
    bp->show();
    Base &br = *bp;
    br.show();
    return 0;
}
