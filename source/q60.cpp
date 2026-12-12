#include <iostream>
using namespace std;

template <class T>
class Exam
{
    public:
        void putPropY();
        static T prop_x;
    private:
        static T prop_y;
};

template <class T>
void Exam<T>::putPropY(){
    cout << Exam<T>::prop_y++; 
}

template <class T>
T Exam<T>::prop_x = 1;

template <class T>
T Exam<T>::prop_y = 1.2;

int main()
{
    Exam<int> obj_i;
    Exam<double> obj_d;

    obj_i.putPropY();
    cout << obj_i.prop_x;
    obj_d.putPropY();

    return 0;
}
