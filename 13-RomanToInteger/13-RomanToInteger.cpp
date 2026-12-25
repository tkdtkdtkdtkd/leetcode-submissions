// Last updated: 12/25/2026, 4:19:15 PM
#include <string>
#include <unordered_map> // Prefer unordered_map for average O(1) access

class Solution {
public:
    int romanToInt(std::string s) {
        // Use an unordered_map for potentially faster lookups
        std::unordered_map<char, int> romanMap = {
            {'I', 1}, {'V', 5}, {'X', 10}, {'L', 50},
            {'C', 100}, {'D', 500}, {'M', 1000}
        };

        int total = 0;
        int n = s.length(); // Use .length() for string size

        // Iterate from right to left for a simpler logic
        for (int i = n - 1; i >= 0; --i) {
            int currentValue = romanMap[s[i]];

            // If the current value is less than the next value (to its right), subtract it
            // This handles cases like IV (5 - 1), IX (10 - 1), XL (50 - 10), etc.
            if (i < n - 1 && currentValue < romanMap[s[i+1]]) {
                total -= currentValue;
            } else {
                total += currentValue;
            }
        }
        return total;
    }
};