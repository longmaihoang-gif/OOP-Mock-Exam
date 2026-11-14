#include <iostream>
#include <cstdlib>
using namespace std;

class ExamA
{
public:
    void* operator new(size_t) throw (const char*);
    void operator delete(void*);
};

void* ExamA::operator new(size_t size) throw (const char*)
{
    void* ptr = malloc(size);
    if (ptr == 0)
        throw "Operator new ExamA";
    return ptr;
}

void ExamA::operator delete(void* ptr)
{
    cout << "Operator delete ExamA" << endl;
    free(ptr);
}

class ExamB
{
    int arr[100];
public:
    void operator delete(void*, size_t) throw (const char*);
};

void ExamB::operator delete(void* ptr, size_t size) throw (const char*)
{
    cout << "Operator delete ExamB" << endl;
    free(ptr);
}

int main()
{
    ExamA* ptr_a = new ExamA;
    delete ptr_a;

    ExamB* ptr_b = new ExamB;
    delete ptr_b;

    return 0;
}
