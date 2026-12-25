class Solution {
public:
    int findTargetSumWays(vector<int>& nums, int target) {
        int sum=accumulate(nums.begin(),nums.end(),0);
        if((sum+target)%2) return 0;
        int amount=(sum+target)/2;
        vector<int>dp(amount+1,0);
        dp[0]=1;
        for(int num:nums){
            for(int to_make=amount;to_make>=num;to_make--){
                dp[to_make]+=dp[to_make-num];
            }
        }
        return dp[amount];
    }
};
