class Solution {
public:
    bool canPartition(vector<int>& nums) {
        int sum=accumulate(nums.begin(),nums.end(),0);
        if(sum%2) return false;
        sum/=2;
        int n=nums.size();
        vector<vector<bool>>dp(n+1,vector<bool>(sum+1,false));
        for(int i=0;i<=n;i++) dp[i][0]=true;
        
        for(int i=1;i<=n;i++){
            for(int target=1;target<=sum;target++){
                if(target-nums[i-1]>=0){
                    dp[i][target]=dp[i-1][target] || dp[i-1][target-nums[i-1]];
                }
                else dp[i][target]=dp[i-1][target];
            }
        }
        return dp[n][sum];
    }
};
