#include <iostream>
using namespace std;
class Exam
{
    int var;
public:
    ~Exam();
    int getVar();
};
Exam::~Exam()
{
}
int Exam::getVar()
{
    return this->var;
}
int main()
{
    Exam obj1 = { 1 };
    Exam obj2 = obj1;
    cout << obj1.getVar() << obj2.getVar();
    return 0;
}
