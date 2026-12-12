#include <iostream>
#include <string>
using namespace std;
class Base{
    public:
        virtual string print() const;
};
string Base::print() const{
    return "B";
}
class Derived : public Base
{
    public:
        virtual string print() const;
};
string Derived::print() const
{
    return "D";
}

void describe(Base p){
    cout << p.print();
}

int main()
{
    Base b;
    Derived d;
    
    describe(b); 
    
    describe(d); 

    return 0;
}
