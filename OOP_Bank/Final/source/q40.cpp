#include <iostream>
using namespace std;
class Base
{
public:
    virtual static void Func();
};
void Base::Func()
{
    cout << "Base";
}
class Derived : public Base
{
public:
    static void Func();
};
void Derived::Func()
{
    cout << "Derived";
}
int main()
{
    Base* ptr = new Base();
    Derived obj_b;
    ptr = &obj_b;
    ptr->Func();
    return 0;
}
