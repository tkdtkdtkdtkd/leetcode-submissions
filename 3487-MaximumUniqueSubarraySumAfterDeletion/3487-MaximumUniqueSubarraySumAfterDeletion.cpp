// Last updated: 12/25/2026, 4:04:34 PM
class Solution {
public:
    int maxSum(vector<int>& nums) {
        sort(nums.begin(),nums.end());
        int n=nums.size();
        if(n==1) return nums[0];
        if(nums[n-1]<=0) return nums[n-1];
        int i=0;
        int sum=0;
        while(i<n){
            while(i<n && nums[i]<=0) i++;
            sum+=nums[i++];
            while(i<n && nums[i]==nums[i-1]) i++;
        }
        return sum;
    }
};