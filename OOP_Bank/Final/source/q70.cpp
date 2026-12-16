#include <iostream>

using namespace std;

int main() {
    try {
        throw 10;
    } catch (...) {
        cout << "Catch All ";
    } catch (int e) {
        cout << "Catch Int: " << e << " ";
    }
    cout << "End";
    return 0;
}
