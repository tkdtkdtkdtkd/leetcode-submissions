// Last updated: 12/25/2026, 4:12:55 PM
class Solution {
public:
    int findKthLargest(vector<int>& nums, int k) {
        int n=nums.size();
        nth_element(nums.begin(),nums.end()-k,nums.end());
        return nums[n-k];
    }
};