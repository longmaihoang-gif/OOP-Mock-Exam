#include <iostream>
using namespace std;
class BaseA
{
    protected:
        int prop_x, prop_y;
    public:
        void setProps(int, int);
};
void BaseA::setProps(int prop_x, int prop_y)
{
    this->prop_x = prop_x;
    this->prop_y = prop_y;
}
class BaseB
{
    public:
        void Func(int);
};
void BaseB::Func(int var_x)
{
    cout << var_x;
}
class DerivedA : public BaseA, public BaseB
{
    public:
        int area();
};
int DerivedA::area()
{
    return (this->prop_x * this->prop_y);
}
class DerivedB : public BaseA, public BaseB
{
    public:
        int area();
};
int DerivedB::area()
{
    return (this->prop_x * this->prop_y / 2);
}
int main()
{
    DerivedA obj_a;
    DerivedB obj_b;
    obj_a.setProps(3, 4);
    obj_b.setProps(4, 5);
    obj_a.Func(obj_a.area());
    obj_b.Func(obj_b.area());
    return 0;
}
