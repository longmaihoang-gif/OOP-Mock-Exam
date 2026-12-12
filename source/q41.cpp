#include <iostream>
#include <exception>
using namespace std;
int main() {
    try {
        int a = 1, b = 0;
        float c;
        c = a/b;
        throw c;
    }
    catch (exception & e) {
        cout << "Exception occurred" << endl;
    }
    catch (...) {
        cout << "An unexpected error";
    }
    return 0;
}
