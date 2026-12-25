class Solution {
public:
    int numDistinct(string s, string t) {
        int ns=s.size(),nt=t.size();
        vector<vector<int>>dp(ns+1,vector<int>(nt+1,-1));
        
        for(int i=0;i<=ns;i++) dp[i][0]=1;
        for(int i=0;i<=nt;i++) dp[0][i]=0;
        dp[0][0]=1;

        for(int i=1;i<=ns;i++){
            for(int j=1;j<=nt;j++){
                dp[i][j]=dp[i-1][j];
                if(s[i-1]==t[j-1]) dp[i][j]+=dp[i-1][j-1];
            }
        }

        return dp[ns][nt];
    }
};
