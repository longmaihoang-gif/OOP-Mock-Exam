#include <iostream>
using namespace std;
void Func(int var_x)
{
    int var_y;
    var_y = 1;
    while (true)
    {
        if (var_y >= var_x)
            throw var_y;
        cout << var_y;
        var_y++;
    }
}
int main()
{
    try
    {
        Func(20);
    }
    catch (int e)
    {
        cout << e;
    }
    return 0;
}
