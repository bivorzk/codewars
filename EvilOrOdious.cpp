#include <bitset>
#include <string>

std::string evil(int n)
{
    std::bitset<32> binary(n); // assuming 32-bit integers

    int count = binary.count(); // count the number of 1's

    if (count % 2 == 0) {
        return "It's Evil!";
    } else {
        return "It's Odious!";
    }
}