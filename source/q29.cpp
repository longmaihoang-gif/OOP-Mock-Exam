#include <iostream>
using namespace std;
class Base
{
    static int count;
public:
    static void Func1();
    static void Func2(int);
    static void Show();
};
int Base::count = 0;
void Base::Func1()
{
    Base::count = 2;
}
void Base::Func2(int x)
{
    Base::count += x;
}
void Base::Show()
{
    cout << Base::count;
}
int main()
{
    Base::Func1();
    Base::Func2(1);
    Base::Show();

    return 0;
}
