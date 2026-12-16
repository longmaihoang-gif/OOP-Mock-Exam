#include <iostream>
#include <exception>
using namespace std;
int main()
{
    try
    {
        int* arr_x = new int[100000000];
        int* arr_y = new int[100000000];
        int* arr_z = new int[100000000];
        int* arr_t = new int[100000000];
        cout << "Success !";
    }
    catch (bad_alloc&)
    {
        cout << "Error !";
    }
    return 0;
}
