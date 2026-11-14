#include <iostream>
using namespace std;
template <typename T>
void Func(T var_x)
{
    int count = 3;
    T arr[count];
    for (int i = 0; i < count; i++)
    {
        arr[i] = var_x++;
        cout << arr[i];
    }
};
int main()
{
    double var_x = 2.1;
    Func(var_x);
    return 0;
}
