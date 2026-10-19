#include <iostream>
using namespace std;
class Exam
{
    int var1, var2, var3;
public:
    Exam(int = 1, int = 3, int = 0);
    ~Exam();
    void Func();
};
Exam::Exam(int var1, int var2, int var3)
{
    this->var1 = var1;
    this->var2 = var2;
    this->var3 = var3;
    this->Func();
}
Exam::~Exam()
{
}
void Exam::Func()
{
    cout << this->var1 << this->var2 << this->var3;
}
int main()
{
    int var1 = 0, var2 = 1, var3 = 2;
    int& ref1 = ++var1;
    int& ref2 = --var2;
    int var4 = var3 + var2 - var3;
    Exam obj(ref1, ref2, var4);
    return 0;
}
