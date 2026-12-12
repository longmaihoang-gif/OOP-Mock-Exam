#include <iostream>
using namespace std;
class Base
{
protected:
    int prop;
public:
    Base();
    Base(int);
    virtual ~Base();
    virtual int getProp();
};
Base::Base()
    : prop(34)
{}
Base::Base(int prop)
    : prop(prop)
{}
Base::~Base()
    {
        if (this->prop < 0)
            throw this->prop;
    }
int Base::getProp()
    {
        if (this->prop < 0)
            throw this->prop;
    }
int main()
{
    try
    {
        Base obj(-25);
        cout << obj.getProp();
    }
    catch (int)
    {
        cout << "Error!";
    }
    return 0;
}
