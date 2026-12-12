#include <iostream>
#include <exception>
using namespace std;
int main()
{
    try
    {
        double* ptr = new double[1000];

        cout << "Memory allocated";
    }
    catch (exception & e)
    {
        cout << "Exception arised";
    }
    return 0;
}
