// Last updated: 12/25/2026, 4:05:08 PM
class Solution {
public:
    long long minEnd(int n, int x) {
        long long temp = x;
        for (long long i = 0; i < n - 1; i++) {
            temp = (temp + 1) | x;
        }
        return temp;
    }
};