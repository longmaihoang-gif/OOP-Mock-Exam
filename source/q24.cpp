#include <iostream>
using namespace std;
template<class T>
class Exam
{
    T prop;
public:
    Exam();
    ~Exam();
};
template<class T>
Exam<T>::Exam()
{
}
template<class T>
Exam<T>::~Exam()
{
}
int main()
{
    Exam<char> obj_c;
    Exam<int> obj_i;
    Exam<double> obj_d;
    cout << sizeof(obj_c) << sizeof(obj_i) << sizeof(obj_d);
    return 0;
}
