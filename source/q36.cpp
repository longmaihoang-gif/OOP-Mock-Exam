#include <iostream>
using namespace std;
class Base
{
    int x;
public:
    Base(int = 1);
    ~Base();
    void Show() const;
};
Base::Base(int x) : x(x)
{
}
Base::~Base()
{
}
void Base::Show() const
{
    cout << this->x;
}
int main()
{
    Base obj(0);
    obj.Show();

    return 0;
}
