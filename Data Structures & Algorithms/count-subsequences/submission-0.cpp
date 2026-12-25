class Solution {
public:
    int numDistinct(string s, string t) {
        int ns=s.size(),nt=t.size();
        vector<vector<int>>dp(ns+1,vector<int>(nt+1,-1));
        
        function<int(int,int)>helper=[&](int i,int j)->int{
            if(j==0) return 1;
            if(i==0) return 0;
            if(dp[i][j]!=-1) return dp[i][j];
            if(s[i-1]==t[j-1]) return helper(i-1,j-1)+helper(i-1,j);
            else return dp[i][j]=helper(i-1,j);
        };

        return helper(ns,nt);
    }
};
