// Last updated: 12/25/2026, 4:09:22 PM
class Solution {
public:
    int totalFruit(vector<int>& fruits) {
        unordered_map<int, int> count;
        int left = 0, ans = 0;

        for (int right = 0; right < fruits.size(); right++) {
            count[fruits[right]]++;

            // Shrink window until there are only 2 types
            while (count.size() > 2) {
                count[fruits[left]]--;
                if (count[fruits[left]] == 0)
                    count.erase(fruits[left]);
                left++;
            }

            ans = max(ans, right - left + 1);
        }

        return ans;
    }
};
