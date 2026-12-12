#include <iostream>
#include <limits>
#include <stdexcept>
using namespace std;

void Func(int c)
{
    if (c < numeric_limits<char>::max())
        throw invalid_argument("Error!");
    else
    {
        cout << "Executed";
    }
}

int main()
{
    try
    {
        Func(256);
    }
    catch (invalid_argument &e)
    {
        cerr << e.what();
        return -1;
    }
    return 0;
}
