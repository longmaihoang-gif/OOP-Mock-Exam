#include <iostream>
#include <exception>

using namespace std;

void my_unexpected() {
    cout << "Unexpected called ";
    exit(0);
}

void foo() throw(int) {
    throw 3.14;
}

int main() {
    set_unexpected(my_unexpected);
    try {
        foo();
    } catch (int) {
        cout << "Caught int ";
    } catch (...) {
        cout << "Caught unknown ";
    }
    return 0;
}
