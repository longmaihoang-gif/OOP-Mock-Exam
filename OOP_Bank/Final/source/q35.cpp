#include <iostream>
using namespace std;
class Base
{
public:
    virtual void Func() const = 0;
};
class DerivedA : virtual public Base
{
public:
    void Func() const;
};
void DerivedA::Func() const
{
    cout << "1";
}
class DerivedB : virtual public Base
{
public:
    void Func() const;
};
void DerivedB::Func() const
{
    cout << "2";
}
class DerivedC : public DerivedA, DerivedB
{
public:
    void Func() const;
};
void DerivedC::Func() const
{
    DerivedB::Func();
}
int main()
{
    DerivedC obj_c;
    DerivedA obj_a;
    DerivedB obj_b;
    Base* arr[3];
    arr[0] = &obj_c;
    arr[1] = &obj_a;
    arr[2] = &obj_b;
    for (int i = 0; i < 3; i++)
        arr[i]->Func();
    return 0;
}
