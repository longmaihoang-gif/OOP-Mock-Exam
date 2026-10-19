#include <iostream>
using namespace std;
class Base
{
    int x;
public:
    Base(int = 0);
    ~Base();
};
Base::Base(int x)
{
    this->x = x;
}
Base::~Base()
{
    cout << this->x;
}
void Func(const Base& obj)
{
    Base *ptr = new Base(3);
    delete ptr;
}
int main()
{
    Base obj(4);
    Func(obj);

    return 0;
}
