#include <iostream>
using namespace std;
struct Struct
{
    class Base
    {
    public:
        void Show(int x, float y = 97.50, char z = 'a')
        {
            cout << x << y << z;
        }
    } obj2;
} obj1;
int main()
{
    obj1.obj2.Show(12, 'b');

    return 0;
}
