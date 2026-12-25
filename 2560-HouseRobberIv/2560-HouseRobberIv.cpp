// Last updated: 12/25/2026, 4:05:23 PM
class Solution {
public:
    int minCapability(vector<int>& nums, int k) {
        int low = *min_element(nums.begin(), nums.end());
        int high = *max_element(nums.begin(), nums.end());
        int ans = high;
        int n = nums.size();

        function<int(int)> helper = [&](int mid) -> int {
            int res = 0, i = 0;
            while (i < n) {
                if (nums[i] <= mid) {
                    i += 2;
                    res++;
                } else
                    i++;
            }
            return res;
        };

        while (low <= high) {
            int mid = (low + high) / 2;
            if (helper(mid) >= k) {
                ans = mid;
                high = mid - 1;
            } else
                low = mid + 1;
        }
        return ans;
    }
};