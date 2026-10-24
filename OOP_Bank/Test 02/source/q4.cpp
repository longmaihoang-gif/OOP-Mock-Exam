#include <iostream>
#include <string>
using namespace std;

class Exam
{
public:
    operator string();
};

Exam::operator string()
{
    return "ITF";
}

int main()
{
    Exam obj;
    string str = obj;
    cout << str;
    return 0;
}
