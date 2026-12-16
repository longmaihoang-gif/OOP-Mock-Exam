#include <iostream>
using namespace std;

template <typename T>
void print(T x)
{
    cout << "T";
}

template <typename T>
void print(T x, double y)
{
    cout << "TD";
}

void print(int x)
{
    cout << "I";
}

int main()
{
    print(5);
    print(5.5);
    print(1, 2.0);
    return 0;
}
