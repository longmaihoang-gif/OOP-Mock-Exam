#include <iostream>
using namespace std;
class BaseA
{
protected:
    int prop_x, prop_y;
public:
    void SetProps(int, int);
};
void BaseA::SetProps(int prop_x, int prop_y)
{
    this->prop_x = prop_x;
    this->prop_y = prop_y;
}
class BaseB
{
public:
    void Print(int);
};
void BaseB::Print(int var_i)
{
    cout << var_i;
}
class DerivedA : public BaseA, public BaseB
{
public:
    int Func();
};
int DerivedA::Func()
{
    return (this->prop_x * this->prop_y);
}
class DerivedB : public BaseA, public BaseB
{
public:
    int Func();
};
int DerivedB::Func()
{
    return (this->prop_x * this->prop_y / 2);
}
int main()
{
    DerivedA obj_a;
    DerivedB obj_b;
    obj_a.SetProps(4, 5);
    obj_b.SetProps(4, 5);
    obj_a.Print(obj_a.Func());
    obj_b.Print(obj_b.Func());
    return 0;
}
