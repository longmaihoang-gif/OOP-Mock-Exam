#include <iostream>
using namespace std;
class Basel
{
	public:
		char c;
};
class Base2
{
	public:
		int c;
};
class Derived : public Basel, public Base2
{
	public:
		void show();
};
void Derived::show()
{
	cout << c;
}
int main(void)
{
	Derived d;
	d.show();
	system("pause");
	return 0;
}
