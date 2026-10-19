#include <iostream>
using namespace std;
class Exam
{
    int var;
public:
    Exam(const Exam&);
    ~Exam();
};
Exam::Exam(const Exam& obj)
{
    this->var = obj.var;
    cout << this->var;
}
Exam::~Exam()
{
}
int main()
{
    Exam obj1;
    Exam obj2 = obj1;
    return 0;
}
