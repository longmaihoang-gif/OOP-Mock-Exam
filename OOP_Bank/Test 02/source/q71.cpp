#include <iostream>
using namespace std;
class Base
{
    int x;
public:
    Base(int);
    Base(const Base&);
    int GetData();
};
Base::Base(int x)
{
    this->x = x;
}
Base::Base(const Base obj)
{
    this->x = obj.x;
}
int Base::GetData()
{
    return this->x;
}
int main()
{
    Base obj1(1);
    Base obj2 = obj1;
    cout << obj2.GetData();

    return 0;
}
