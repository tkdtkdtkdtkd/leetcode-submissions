// Last updated: 12/25/2026, 4:17:39 PM
class Solution {
public:
    bool canJump(vector<int>& nums) {
        int n=nums.size();
        //dp[i] indicates whether its possible to reach dp[i]
        vector<bool>dp(n,false);
        dp[0]=true;
        int max_jump=nums[0];
        for(int i=1;i<n;i++){
            if(dp[i-1]==true && max_jump>=1) dp[i]=true;
            else dp[i]=false;
            max_jump--;
            max_jump=max(max_jump,nums[i]);
        }
        return dp[n-1];
    }
};