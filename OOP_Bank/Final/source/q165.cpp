#include <iostream>
#include <vector>
using namespace std;
int main()
{
    vector<int> obj;

    obj.assign(3, 4);

    for (int i = 0; i < obj.size(); i++)
    {
        cout << obj[i];
    }
    return 0;
}
