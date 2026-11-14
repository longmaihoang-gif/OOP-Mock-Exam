#include <iostream>
using namespace std;

class Animal
{
public:
    virtual void Sound()
    {
        cout << "A";
    }
};

class Dog : public Animal
{
public:
    void Sound()
    {
        cout << "D";
    }
};

class Puppy : public Dog
{
public:
    void Sound()
    {
        cout << "P";
    }
};

int main()
{
    Animal* a = new Puppy();
    a->Sound();
    delete a;
    return 0;
}
