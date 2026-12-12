#include <iostream>
using namespace std;
template<int n>
struct Exam
{
    static const int prop = 2 * Exam<n - 1>::prop;
};
template<>
struct Exam<0>
{
    static const int prop = 1;
};
int main()
{
    cout << Exam<10>::prop;
    return 0;
}
