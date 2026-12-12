#include <iostream>
using namespace std;
int main()
{
    try
    {
        throw 1;
    }
    catch (int& e)
    {
        cout << "exception number " << e;
        return 0;
    }
    cout << "No exception";
    return 0;
}
