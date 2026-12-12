#include <iostream>
using namespace std;

class Base
{
    public:
        int x, y;
        Base(int, int);
};

Base::Base(int i, int j)
{
    this->x = i;
    this->y = j;
}

class Derived : public Base
{
    public:
        Derived(int, int);
        void print();
};

Derived::Derived(int i, int j) : x(i), y(j) 
{ }

void Derived::print()
{
    cout << this->x << this->y;
}

int main(void)
{
    Derived q(10, 10);
    q.print();
    return 0;
}
