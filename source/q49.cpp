#include <iostream>
using namespace std;

class Base {
protected:
    int a;
public:
    Base() : a(20) {}
};

class derived : public Base {
    int a;
public:
    derived() : a(10) {}
    void math() {
        // Fill your code here
    }
};

int main() {
    derived obj;
    obj.math();
    return 0;
}
