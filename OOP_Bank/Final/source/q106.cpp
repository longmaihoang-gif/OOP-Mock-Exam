#include <iostream>
using namespace std;

int main()
{
    int var_i = -12;
    try
    {
        cout << "Inside try" << endl;
        if (var_i < 0)
        {
            throw var_i;
            cout << "After throw" << endl;
        }
    }
    catch (int var_i)
    {
        cout << "Exception Caught" << endl;
    }
    cout << "After catch" << endl;
    return 0;
}
