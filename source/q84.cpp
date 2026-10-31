#include <iostream>
using namespace std;

template <class T>
class Exam
{
public:
    Exam();
    ~Exam();
    T Func1(T);
    T Func2(T);
};

template <class T>
Exam<T>::Exam()
{
}

template <class T>
Exam<T>::~Exam()
{
}

template <class T>
T Exam<T>::Func1(T var_x)
{
    return var_x;
}

template <class T>
T Exam<T>::Func2(T var_x)
{
    return var_x;
}

int main()
{
    Exam<int> obj_i;
    Exam<double> obj_d;
    cout << obj_i.Func1(200) << obj_d.Func2(3.123);
    return 0;
}
