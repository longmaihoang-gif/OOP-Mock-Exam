#include <iostream>
#include <stdexcept>
using namespace std;

void test(int x) {
    if (x == 0) throw out_of_range("Zero");
    throw logic_error("Other");
}

int main() {
    try {
        test(0);
    }
    catch (const logic_error& e) {
        cout << "Caught logic_error: " << e.what();
    }
    catch (const out_of_range& e) {
        cout << "Caught out_of_range: " << e.what();
    }
    return 0;
}
