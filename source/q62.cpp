#include <iostream>
#include <string>
#include <stdexcept>
using namespace std;

int main() {
    string s1 = "100pts";
    string s2 = "pts100";
    try {
        int a = stoi(s1);
        cout << a << " ";
        int b = stoi(s2);
        cout << b << " ";
    }
    catch (const invalid_argument& e) {
        cout << "Inv";
    }
    catch (const out_of_range& e) {
        cout << "Out";
    }
    return 0;
}
