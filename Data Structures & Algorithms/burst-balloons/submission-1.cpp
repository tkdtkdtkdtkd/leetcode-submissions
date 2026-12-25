class Solution {
public:
    int maxCoins(vector<int>& nums) {
        nums.insert(nums.begin(),1);
        nums.push_back(1);
        int n=nums.size();
        vector<vector<int>>dp(n-1,vector<int>(n-1,-1));
        
        function<int(int,int)>dfs=[&](int l,int r)->int{
            if(l>r) return 0;
            if(dp[l][r]!=-1) return dp[l][r];
            int res=0;
            for(int i=l;i<=r;i++){
                int coins=nums[l-1]*nums[i]*nums[r+1]+dfs(l,i-1)+dfs(i+1,r);
                res=max(res,coins);
            }
            return dp[l][r]=res;
        };
        
        return dfs(1,n-2);
    }
};
