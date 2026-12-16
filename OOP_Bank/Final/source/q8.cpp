#include <iostream>
#include <exception>
using namespace std;
void terminator()
{
		cout << "Terminate";
}
void(*old_terminate)() = set_terminate(terminator);
class Botch
{
	public:
		class Fruit {};
		void f()
		{
				cout << "One";
				throw Fruit();
		}
		~Botch()
		{
				throw 'c';
		}
};
int main()
{
		try
		{
				Botch b;
				b.f();
		}
		catch (...)
		{
				cout << "Inside_catch";
		}
		system("pause");
		return 0;
}
