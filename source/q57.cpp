#include <iostream>
using namespace std;

class polygon
{
protected:
    int width, height;
public:
    void set_values(int a, int b);
};

void polygon::set_values(int a, int b)
{
    this->width = a; 
    this->height = b;
}

class output1
{
public:
    void output(int);
};

void output1::output(int i)
{
    cout << i;
}

class rectangle : public polygon, public output1
{
public:
    int area();
};

int rectangle::area()
{
    return (this->width * this->height);
}

class triangle : public polygon, public output1
{
public:
    int area();
};

int triangle::area()
{
    return (this->width * this->height / 2);
}

int main()
{
    rectangle rect;
    triangle trgl;
    
    rect.set_values(4, 5);
    trgl.set_values(4, 5);
    
    rect.output(rect.area()); 
    trgl.output(trgl.area());
    
    return 0;
}
