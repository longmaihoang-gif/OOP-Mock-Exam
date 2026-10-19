#include <iostream>
using namespace std;

class Exam
{
public:
    int prop;
    Exam* operator->();
};

Exam* Exam::operator->()
{
    return this;
}

int main()
{
    Exam obj;
    obj->prop = 10;
    cout << obj.prop << obj->prop;
    return 0;
}
