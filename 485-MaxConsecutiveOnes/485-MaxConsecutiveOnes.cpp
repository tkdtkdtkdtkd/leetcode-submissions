// Last updated: 12/25/2026, 4:11:02 PM
class Solution {
public:
    int findMaxConsecutiveOnes(vector<int>& nums) {
        int n=nums.size(),ans=0,count=0;
        for(int i=0;i<n;i++){
            if(nums[i]==0) count=0;
            else count++;
            ans=max(ans,count);
        }
        return ans;
    }
};