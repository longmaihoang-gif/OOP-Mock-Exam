#include <iostream>
using namespace std;
class ExamA
{
    mutable int prop;
    public:
        ExamA();
        ~ExamA();
};
ExamA::ExamA()
{
    cout << "IT"; 
}
ExamA::~ExamA()
{
    cout << "ITF"; 
}

class ExamB : public ExamA
{
    public:
        ExamB();
        ~ExamB();
};
ExamB::ExamB()
{
    cout << "DUT"; 
}
ExamB::~ExamB()
{
    cout << "DHBK"; 
}

int main()
{
    ExamB obj; 

    return 0;

}
