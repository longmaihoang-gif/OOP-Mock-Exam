#include <iostream>
#include <typeinfo>
using namespace std;

struct Base {
    virtual ~Base() {}
};

struct Derived : public Base {
    int val = 99;
};

struct Other : public Base {};

int main() {
    Base* b_ptr = new Other();
    try {
        Derived* d_ptr = dynamic_cast<Derived*>(b_ptr);
        if (d_ptr == nullptr) {
            cout << "PtrNull ";
        }
        Derived& d_ref = dynamic_cast<Derived&>(*b_ptr);
        cout << d_ref.val;
    }
    catch (const bad_cast& e) {
        cout << "RefBadCast";
    }
    delete b_ptr;
    return 0;
}
