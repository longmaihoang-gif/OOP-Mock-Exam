#include <iostream>
using namespace std;
class Exam
{
    int var;
public:
    Exam(int = 1);
    ~Exam();
    void Func();
};
Exam::Exam(int var)
{
    var = var;
}
Exam::~Exam()
{
}
void Exam::Func()
{
    cout << this->var;
}
int main()
{
    Exam* ptr = new Exam;
    ptr->Func();
    return 0;
}
