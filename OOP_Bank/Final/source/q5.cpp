#include <iostream>
using namespace std;
int main()
{
    int var_x = 5, var_y;
    var_y = ++var_x * ++var_x;
    cout << var_x << var_y;
    var_x = 5;
    var_y = var_x++ * ++var_x;
    cout << var_x << var_y;
    return 0;
}
