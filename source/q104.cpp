#include <iostream>
using namespace std;

class Base
{
public:
    virtual void Func();
};

void Base::Func()
{
    cout << "1";
}

class DerivedA : public Base
{
public:
    void Func();
};

void DerivedA::Func()
{
    cout << "2";
}

class DerivedB : public DerivedA
{
public:
    void Func();
};

void DerivedB::Func()
{
    cout << "3";
}

int main()
{
    Base* ptr;
    Base obj;
    DerivedA obj_a;
    DerivedB obj_b;

    ptr = &obj;
    ptr->Func();

    ptr = &obj_a;
    ptr->Func();

    ptr = &obj_b;
    ptr->Func();

    return 0;
}
