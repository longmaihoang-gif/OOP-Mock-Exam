#include <iostream>
using namespace std;
class Base
{
public:
    static int count;
    Base();
};
int Base::count = 0;
Base::Base()
{
    cout << Base::count++;
}
int main()
{
    Base obj1, obj2, obj3;
    cout << obj1.count;

    return 0;
}
