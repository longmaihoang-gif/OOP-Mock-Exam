#include <iostream>
using namespace std;
template <typename T>
class Exam
{
    T var_x;

public:
    static int count;
    Exam();
    ~Exam();
};

template <typename T>
int Exam<T>::count = 0;

template <typename T>
Exam<T>::Exam()
{
    Exam<T>::count++;
}

template <typename T>
Exam<T>::~Exam()
{
}

int main()
{
    Exam<int> obj_x;
    Exam<int> obj_y;
    Exam<double> obj_z;
    cout << Exam<int>::count << " " << Exam<double>::count;
    return 0;
}
