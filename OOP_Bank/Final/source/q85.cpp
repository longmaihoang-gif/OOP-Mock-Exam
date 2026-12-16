#include <iostream>
#include <string>
#include <stdexcept>
using namespace std;

int main() {
    string str = "Alice";
    try {
        cout << str.substr(2, 10) << " ";
        cout << str.substr(6, 2) << " ";
    }
    catch (const out_of_range& e) {
        cout << "OutBound";
    }
    catch (const exception& e) {
        cout << "GeneralEx";
    }
    return 0;
}
