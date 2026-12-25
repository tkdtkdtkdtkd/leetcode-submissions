class Solution {
public:
    int findTargetSumWays(vector<int>& nums, int target) {
        int n=nums.size();
        int total=accumulate(nums.begin(),nums.end(),0);
        vector<vector<int>>dp(n+1,vector<int>(2*total+1,0));
        dp[0][total]=1;
        for(int i=1;i<=n;i++){
            int num=nums[i-1];
            for(int sum=-total;sum<=total;sum++){
                dp[i][sum+num+total]+=dp[i-1][sum+total];
                dp[i][sum-num+total]+=dp[i-1][sum+total];
            }
        }
        return dp[n][target+total];
    }
};