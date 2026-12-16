#include <iostream>
#include <exception>
using namespace std;

class MyException : public exception
{
    virtual const char* what() const throw()
    {
        return "Error!";
    }
} me;

int main()
{
    try
    {
        throw me;
    }
    catch (exception& e)
    {
        cout << e.what();
    }
    return 0;
}
