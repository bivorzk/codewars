#include <cmath>
bool PythagoreanTriple(const int a, const int b, const int c)
{
    int x = pow(a, 2);
    int y = pow(b, 2);
    int v = pow(c, 2);

    if (v - (x+y) == 0)
    {
        return true;
    }
    else {
        return false;
    }
    
    // add a default return statement
    return false;
}