// Last updated: 12/25/2026, 4:11:45 PM
class Solution {
public:
    bool isPowerOfThree(int n) {
        if (n == 1)
            return true;

        int x = 1;
        while (1LL * pow(3, x) < n)
            x++;
        if (1LL * pow(3, x) == n)
            return true;
        return false;
    }
};