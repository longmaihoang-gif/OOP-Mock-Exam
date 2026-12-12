#include <iostream>
using namespace std;
namespace ExamA
{
    int var_x = 4;
}
namespace ExamB
{
    int var_x = 13;
}
int main()
{
    int var_x = 16;
    ExamA::var_x;
    ExamB::var_x;
    cout << var_x;
    return 0;
}
