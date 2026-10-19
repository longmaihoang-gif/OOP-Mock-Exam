#include <iostream>
using namespace std;
class Exam
{
public:
    Exam(int = 0);
    void Func();
private:
    int prop;
};
Exam::Exam(int prop)
{
    this->prop = prop;
}
void Exam::Func()
{
    cout << "Executed";
}
int main()
{
    Exam* ptr = 0;
    ptr->Func();
    return 0;
}
