#include <iostream>
using namespace std;

int main()
{
    int var_x = 5;
    try
    {
        if (var_x < 0)
            throw "Error!";
        cout << var_x;
    }
    catch (const char* e)
    {
        cout << e;
    }
    return 0;
}
