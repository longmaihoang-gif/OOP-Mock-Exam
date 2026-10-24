#include <iostream>
using namespace std;
void Func(int, int = 5);
class Base
{
    int x, y;
public:
    void Func(int, int = 5);
};
void Base::Func(int x, int y)
{
    this->x = x;
    this->y = y;
    cout << ++x % --y;
}
int main()
{
    Base obj;
    obj.Func(5, 5);

    return 0;
}
