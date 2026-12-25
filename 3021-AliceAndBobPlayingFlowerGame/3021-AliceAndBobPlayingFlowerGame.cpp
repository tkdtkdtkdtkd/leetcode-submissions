// Last updated: 12/25/2026, 4:05:05 PM
class Solution {
public:
    int noOfOddNumbers(int x) {
        if (x % 2)
            return (x + 1) / 2;
        else
            return x / 2;
    }

    int noOfEvenNumbers(int x) { return x / 2; }

    using ll = long long;

    long long flowerGame(int n, int m) {
        ll odd_before_n = noOfOddNumbers(n);
        ll odd_before_m = noOfOddNumbers(m);
        ll even_before_n = noOfEvenNumbers(n);
        ll even_before_m = noOfEvenNumbers(m);
        return odd_before_n * even_before_m + odd_before_m * even_before_n;
    }
};