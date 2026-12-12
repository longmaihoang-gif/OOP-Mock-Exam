#include <iostream>
using namespace std;

class M
{
public:
    M()
    {
        cout << "M";
    }
};

class N
{
public:
    N()
    {
        cout << "N";
    }
};

class P : public N, public M
{
public:
    P()
    {
        cout << "P";
    }
};

int main()
{
    P obj;
    return 0;
}
