#include <iostream>
using namespace std;

class Base
{
    int prop; 
    public:
        Base();
        void Func();
};

Base::Base() : prop(0) 
{
}

void Base::Func()
{
    
    this->prop++; 
    cout << this->prop; 
}

class Derived : public Base 
{
    
};

int main()
{
    Derived obj; 
    obj.Func();  
    return 0;
}
