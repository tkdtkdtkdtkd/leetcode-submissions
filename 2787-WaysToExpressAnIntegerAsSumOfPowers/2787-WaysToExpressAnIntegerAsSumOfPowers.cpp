// Last updated: 12/25/2026, 4:05:21 PM
class Solution {
public:

    const int MOD=1e9+7;

    int numberOfWays(int n, int x) {
        int xth_root=1;
        while(pow(xth_root+1,x)<=n) xth_root++;
        vector<int>powers;
        for(int i=1;i<=xth_root;i++) powers.push_back(pow(i,x));
        vector<vector<int>>dp(n+1,vector<int>(xth_root+1,0));
        for(int j=0;j<=xth_root;j++) dp[0][j]=1;
        for(int i=1;i<=n;i++){
            for(int j=1;j<=xth_root;j++){
                dp[i][j]=dp[i][j-1];
                if(i>=powers[j-1]) dp[i][j]=(dp[i][j]+dp[i-powers[j-1]][j-1])%MOD;
            }
        }
        return dp[n][xth_root];
    }
};