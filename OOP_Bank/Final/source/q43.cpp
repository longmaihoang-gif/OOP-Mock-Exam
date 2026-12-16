#include <iostream>
using namespace std;
class Base
{
    int prop;
public:
    virtual void Func() = 0;
};
class Derived : public Base
{
public:
    void Func();
};
void Derived::Func()
{
    cout << "ITF";
}
int main()
{
    Derived obj;
    obj.Func();
    return 0;
}
