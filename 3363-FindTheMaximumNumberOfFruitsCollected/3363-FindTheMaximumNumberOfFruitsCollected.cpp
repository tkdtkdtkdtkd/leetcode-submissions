// Last updated: 12/25/2026, 4:04:47 PM
class Solution {
public:
    int maxCollectedFruits(vector<vector<int>>& fruits) {
        int n = fruits.size();
        int ans=0;
        for (int k = 0; k < n; k++) {
            ans += fruits[k][k];
        }
        function<void()> helper=[&]()->void{
            vector<vector<int>> dp(n, vector<int>(n, 0));
            dp[0][n-1]=fruits[0][n-1];
            for(int i=1;i<n;i++){
                for(int j=1;j<n;j++){
                    if(j>i && i+j>=n-1){
                        int d1=max(dp[i-1][j-1],dp[i-1][j]);
                        int d2=0;
                        if(j+1<n) d2=dp[i-1][j+1];
                        dp[i][j]=fruits[i][j]+max(d1,d2);
                    }
                }
            }
            ans+=dp[n-2][n-1];
        };
        helper();
        for(int i=0;i<n;i++) for(int j=0;j<i;j++) swap(fruits[i][j],fruits[j][i]);
        helper();
        return ans;
    }
};