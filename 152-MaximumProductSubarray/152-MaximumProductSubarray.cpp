// Last updated: 12/25/2026, 4:14:36 PM
class Solution {
public:
    int maxProduct(vector<int>& nums) {
        int pre = 1, suf = 1, n = nums.size(), ans = INT_MIN;
        for (int i = 0; i < n; i++) {
            if (pre == 0)
                pre = 1;
            if (suf == 0)
                suf = 1;
            pre *= nums[i];
            suf *= nums[n - 1 - i];
            ans =max(ans,max(suf, pre)) ;
        }
        return ans;
    }
};