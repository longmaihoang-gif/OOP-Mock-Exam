#include <iostream>
using namespace std;
class Base
{
    int _x;
public:
    Base(int x) : _x(x)
    {
        cout << "A";
    }
};
class Child : public Base
{
    int _y;
public:
    Child(int x, int y) : Base(x), _y(y)
    {
        cout << "B";
    }
};
int main()
{
    Child c1(1, 2);
    system("pause");
    return 0;
}
