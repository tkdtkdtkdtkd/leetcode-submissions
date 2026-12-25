class Solution {
public:
    bool isInterleave(string s1, string s2, string s3) {

        int m=s1.size(),n=s2.size(),o=s3.size();
        if(m+n!=o) return false;

        // function<bool(int,int)>helper=[&](int i,int j)->bool{
        //     int k=i+j;
        //     if(i==0 && j==0) return true;
        //     bool take1=false,take2=false;
        //     if(i>0 && s1[i-1]==s3[k-1]) take1=helper(i-1,j);
        //     if(j>0 && s2[j-1]==s3[k-1]) take2=helper(i,j-1);
        //     return take1 || take2;
        // };

        vector<vector<int>>dp(m+1,vector<int>(n+1,false));
        dp[0][0]=true;

        for(int i=0;i<=m;i++){
            for(int j=0;j<=n;j++){
                int k=i+j;
                bool take1=false,take2=false;
                if(i>0 && s1[i-1]==s3[k-1]) take1=dp[i-1][j];
                if(j>0 && s2[j-1]==s3[k-1]) take2=dp[i][j-1];
                dp[i][j]=dp[i][j] || take1 || take2;
            }
        }

        return dp[m][n];
    }
};
