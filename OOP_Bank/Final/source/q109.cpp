#include <iostream>
using namespace std;

class Base
{
public:
    Base()
    {
        cout << "Base()";
    }
    Base(int x)
    {
        cout << "Base(int x)";
    }
    ~Base()
    {
        cout << "~Base()";
    }
};

class Child : public Base
{
public:
    Child() : Base()
    {
        cout << "Child()";
    }
    Child(int x) : Base(x)
    {
        cout << "Child(int x)";
    }
    ~Child()
    {
        cout << "~Child()";
    }
};

int main()
{
    Child();
    Child(1);
    return 0;
}
