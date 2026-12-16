#include <iostream>
using namespace std;
int main()
{
		try
		{
				try
				{
						throw 20;
				}
				catch (int e)
				{
						cout << "Inner Catch" << endl;
						throw;
				}
		}
		catch (int e)
		{
				cout << "Outer Catch" << endl;
		}
		return 0;
}
