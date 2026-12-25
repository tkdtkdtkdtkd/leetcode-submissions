// Last updated: 12/25/2026, 4:06:15 PM
class Solution {
public:
    int maxTotalFruits(vector<vector<int>>& fruits, int startPos, int k) {
        int left = 0, right = 0;
        int n = fruits.size();
        int sum = 0, ans = 0;

        function<int(int, int)> step = [&](int left, int right) -> int {
            return fruits[right][0] - fruits[left][0] +
                   min(abs(startPos - fruits[left][0]),
                       abs(startPos - fruits[right][0]));
        };

        while (right < n) {
            sum += fruits[right][1];
            while (left <= right && step(left, right) > k) {
                sum -= fruits[left][1];
                left++;
            }
            ans = max(ans, sum);
            right++;
        }
        return ans;
    }
};