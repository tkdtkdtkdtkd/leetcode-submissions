// Last updated: 12/25/2026, 4:11:22 PM
class Solution {
public:

    bool f(int i,int sum,vector<int>& nums,vector<vector<int>>&dp){
        if(i==0) return (nums[i]==sum);
        if(sum==0) return true;
        if(i<0) return false;
        if(dp[i][sum]!=-1) return dp[i][sum];
        bool take=false;
        if(sum>=nums[i]) take=f(i-1,sum-nums[i],nums,dp);
        bool notTake=f(i-1,sum,nums,dp);
        return dp[i][sum]=(take || notTake);
    }

    bool canPartition(vector<int>& nums) {
        int sum=accumulate(nums.begin(),nums.end(),0),n=nums.size();
        if(sum%2) return false;
        sum/=2;
        vector<vector<bool>>dp(n,vector<bool>(sum+1,false));
        for(int i=0;i<n;i++) dp[i][0]=true;

        for(int i=0;i<n;i++){
            for(int j=0;j<=sum;j++){
                if(i==0) dp[i][j]=(nums[i]==j);
                else{
                    bool take=false;
                    if(j>=nums[i]) take=dp[i-1][j-nums[i]];
                    bool notTake=dp[i-1][j];
                    dp[i][j]=(take || notTake);
                }
            }
        }
        return dp[n-1][sum];
    }
};