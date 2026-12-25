// Last updated: 12/25/2026, 4:17:34 PM
class Solution {
public:
    int factorial(int n) {
        return (n == 0) ? 1 : n * factorial(n - 1);
    }

    string getPermutation(int n, int k) {
        string numbers;
        for (int i = 1; i <= n; i++) {
            numbers.push_back('0' + i);
        }
        
        string result;
        k--; // convert to 0-based index
        
        while (n > 0) {
            int fact = factorial(n - 1);
            int index = k / fact;
            result.push_back(numbers[index]);
            numbers.erase(numbers.begin() + index);
            k %= fact;
            n--;
        }
        
        return result;
    }
};