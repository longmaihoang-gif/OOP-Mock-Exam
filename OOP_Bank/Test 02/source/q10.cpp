#include <iostream>
using namespace std;

class BaseA
{
public:
    BaseA& operator=(const BaseA&);
};

BaseA& BaseA::operator=(const BaseA& obj)
{
    cout << "AOBaseA.";
    return *this;
}

class BaseB
{
    BaseA arr[2];
};

int main()
{
    BaseB obj1, obj2;
    obj1 = obj2;
    return 0;
}
