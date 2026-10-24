#include <iostream>
using namespace std;
class ExamA
{
    int prop;
public:
    ExamA();
    ~ExamA();
};
ExamA::ExamA()
{
    cout << "ITF";
}
ExamA::~ExamA()
{
}
class ExamB
{
    static ExamA prop;
public:
    ExamB();
    ~ExamB();
    static ExamA getProp();
};
ExamA ExamB::prop;
ExamB::ExamB()
{
    cout << "DUT";
}
ExamB::~ExamB()
{
}
ExamA ExamB::getProp()
{
    return ExamB::prop;
}
int main()
{
    ExamB obj_b;
    ExamA obj_x = obj_b.getProp();
    ExamA obj_y = obj_b.getProp();
    ExamA obj_z = obj_b.getProp();
    return 0;
}
