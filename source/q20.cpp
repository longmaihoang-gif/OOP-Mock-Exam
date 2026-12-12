#include<iostream>
using namespace std;
class Base
{
    public:
        void fun();
        void fun(int);
};
void Base::fun()
{
    cout << "1";
}
void Base::fun(int i)
{
    cout << "2";
}
class Derived : public Base
{
    public:
        void fun();
};
void Derived::fun()
{
    cout << "3";
}
int main()
{
    Derived d;
    d.fun(5);
    system("pause");
    return 0;
}
