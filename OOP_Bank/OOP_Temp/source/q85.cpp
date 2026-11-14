#include <iostream>
using namespace std;

class BaseA
{
protected:
    int x;

public:
    BaseA();
    void Show();
};

BaseA::BaseA()
{
    this->x = 5;
}

void BaseA::Show()
{
    cout << this->x;
}

class BaseB
{
protected:
    int x;

public:
    BaseB();
    void Show();
};

BaseB::BaseB()
{
    this->x = 10;
}

void BaseB::Show()
{
    cout << this->x;
}

class Derive : public BaseA, public BaseB
{
};

int main()
{
    Derive obj;
    obj.BaseA::Show();
    return 0;
}
