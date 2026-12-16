#include <iostream>
using namespace std;

int dtor_count = 0;

class Resource {
public:
    Resource() {}
    ~Resource() { dtor_count++; }
};

void process() {
    Resource r1;
    Resource* r2 = new Resource();
    throw 100;
    delete r2;
}

int main() {
    try {
        process();
    } catch (...) {
        // Bắt ngoại lệ
    }
    cout << dtor_count;
    return 0;
}
