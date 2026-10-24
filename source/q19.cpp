#include <iostream>
using namespace std;

class MotorVehicle {
public:
    virtual void describe() const { cout << "MotorVehicle\n"; }
};

class Car : public MotorVehicle {
public:
    void describe() const override { cout << "Car\n"; }
};

void testDrive(int type) {
    try {
        if (type == 1) throw Car();
        else throw MotorVehicle();
    } catch (const MotorVehicle& e) {
        cout << "Caught MotorVehicle reference\n";
    } catch (const Car& e) {
        cout << "Caught Car reference\n";
    }
}

int main() {
    testDrive(1);
    return 0;
}
