#include <iostream>
#include <cstring>
#include <exception>
using namespace std;

int main()
{
    try
    {
        char *ptr;
        strcpy(ptr, "ITF");
    }
    catch (const exception &e)
    {
        cout << "Caught exception";
    }
    return 0;
}
