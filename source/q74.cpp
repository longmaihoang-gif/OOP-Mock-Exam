#include <iostream>
using namespace std;

struct A
{
    virtual void f()
    {
        cout << "A";
    }
};

struct B : A
{
    virtual void f()
    {
        cout << "B";
    }
};

struct C : A
{
    virtual void f()
    {
        cout << "C";
    }
};

void f(A *arg)
{
    B *bp = dynamic_cast<B *>(arg);
    C *cp = dynamic_cast<C *>(arg);
    if (bp)
        bp->f();
    else if (cp)
        cp->f();
    else
        arg->f();
}

int main()
{
    A aobj;
    C cobj;
    A *ap = &cobj;
    A *ap2 = &aobj;
    f(ap);
    f(ap2);
    return 0;
}
