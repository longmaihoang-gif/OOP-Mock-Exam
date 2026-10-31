#include <iostream>
using namespace std;

class Distance
{
    int feet;
    int inches;
public:
    Distance(int f, int i) : feet(f), inches(i) {}
    operator int() const
    {
        return feet * 12 + inches;
    }
};

int main()
{
    Distance d(2, 6);
    int total_inches = d;
    cout << total_inches;
    return 0;
}
