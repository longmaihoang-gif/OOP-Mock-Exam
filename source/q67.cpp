#include <iostream>
using namespace std;
class Base
{
public:
    virtual void Func();
};
void Base::Func()
{
    cout << "Base";
}
class Derived : public Base
{
private:
    void Func();
};
void Derived::Func()
{
    cout << "Derived";
}
int main()
{
    Base *ptr = new Base();
    Derived obj;
    ptr = &obj;
    ptr->Func();
    return 0;
}
