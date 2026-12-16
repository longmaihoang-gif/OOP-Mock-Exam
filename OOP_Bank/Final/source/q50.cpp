#include <iostream>
using namespace std;
template <class T, int max>
int Func(T arr[], int var_x)
{
    int var_y = max;
    for (int i = 0; i < var_x; i++)
        if (arr[i] < var_y)
            var_y = arr[i];
    return var_y;
}
int main()
{
    int arr_x[] = { 10, 20, 15, 12 };
    int var_x = sizeof(arr_x) / sizeof(arr_x[0]);
    char arr_y[] = { 1, 2, 3 };
    int var_y = sizeof(arr_y) / sizeof(arr_y[0]);
    cout << Func<int, 10000>(arr_x, var_x) << Func<char, 256>(arr_y, var_y);
    return 0;
}
