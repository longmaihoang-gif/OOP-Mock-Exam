#include "iostream"
using namespace std;

class Base
{
    int prop;
    public:
        Base(int = 0);
        void Func();
};

Base::Base(int prop) : prop(prop)
{ }

void Base::Func()
{
    cout << this->prop;
}

class Derived : public Base
{
    int prop_d;
    public:
        Derived(int = 0);
        void Func();
};

Derived::Derived(int prop_d)
{
    this->prop_d = prop_d;
}

void Derived::Func()
{
    cout << this->prop_d;
}

int main()
{
    Base obj_b(10);
    Base& obj_r = obj_b;

    Derived obj_d(20);

    obj_r = obj_d;

    obj_d.Func();

    return 0;
}
