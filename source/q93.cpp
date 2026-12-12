#include <iostream>
#include <string>
using namespace std;

int main()
{
    int num = 3;
    try
    {
        if (num == 1)
        {
            throw 5;
        }
        if (num == 2)
        {
            throw 1.1f;
        }
        if (num != 1 || num != 2)
        {
            throw string("Error!");
        }
    }
    catch (int a)
    {
        cout << a;
    }
    catch (float b)
    {
        cout << b;
    }
    catch (...)
    {
        cout << "Error!";
    }
    return 0;
}
