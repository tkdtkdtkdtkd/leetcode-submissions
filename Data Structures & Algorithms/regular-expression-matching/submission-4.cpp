class Solution {
public:
    bool isMatch(string s, string p) {

        int m=s.size(),n=p.size();
        vector<vector<int>>dp(m+1,vector<int>(n+1,-1));

        function<bool(int,int)> dfs= [&](int i,int j)->int{
            if(j==n) return (i==m);
            if(dp[i][j]!=-1) return dp[i][j];
            bool match=(i<m && (s[i]==p[j] || p[j]=='.'));
            if(j+1<n && p[j+1]=='*'){
                return dp[i][j]=dfs(i,j+2) || (match && dfs(i+1,j));
            }
            if(match) return dp[i][j]=dfs(i+1,j+1);
            return dp[i][j]=false;
        };

        return dfs(0,0);
    }
};
