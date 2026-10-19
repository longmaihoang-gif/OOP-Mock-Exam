#include <iostream>
using namespace std;

struct Struct
{
public:
    int Addition(int, int = 10);
    double Addition(int, double);
};

int Struct::Addition(int x, int y)
{
    return (x *= y + 2);
}

int main()
{
    Struct obj;
    cout << obj.Addition(1) << obj.Addition(3, 4);
    return 0;
}
