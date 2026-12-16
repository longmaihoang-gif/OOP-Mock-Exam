#include <iostream>
using namespace std;

struct Base {
    virtual void print() const { cout << "Base"; }
};

struct Derived : public Base {
    void print() const override { cout << "Derived"; }
};

int main() {
    try {
        try {
            throw Derived();
        }
        catch (Base& e) {
            cout << "Catch1:";
            e.print();
            cout << " ";
            throw e;
        }
    }
    catch (Derived& e) {
        cout << "Catch2_Derived";
    }
    catch (Base& e) {
        cout << "Catch2_Base:";
        e.print();
    }
    return 0;
}
