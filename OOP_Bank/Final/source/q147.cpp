#include <cstring>
#define strcpy_s(dst, src) strcpy(dst, src)
#include <iostream>
#include <string>
using namespace std;
class Exam
{
    char arr1[50];
    char arr2[50];
public:
    Exam(char*);
    int Func();
};
Exam::Exam(char* s)
{
    strcpy_s(this->arr1, s);
}
int Exam::Func()
{
    int i = 0, j = 0;
    while (*(this->arr1 + i))
        if (*(this->arr1 + i++) == ' ')
            *(this->arr2 + j++) = *(this->arr1 + i);
    *(this->arr2 + j) = 0;
    return strlen(this->arr2);
}
int main()
{
    char arr[] = "Khoa CNTT DHBK-DHDN!";
    Exam obj(arr);
    cout << obj.Func();
    return 0;
}
