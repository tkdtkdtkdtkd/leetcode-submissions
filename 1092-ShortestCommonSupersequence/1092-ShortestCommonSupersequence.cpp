// Last updated: 12/25/2026, 4:08:38 PM
class Solution {
public:
    string shortestCommonSupersequence(string str1, string str2) {
        int m=str1.size(),n=str2.size();
        vector<vector<int>>dp(m+1,vector<int>(n+1,0));

        for(int i=0;i<=m;i++){
            for(int j=0;j<=n;j++){
                if(i==0) dp[i][j]=j;
                if(j==0) dp[i][j]=i;
            }
        }

        for(int i=1;i<=m;i++){
            for(int j=1;j<=n;j++){
                if(str1[i-1]==str2[j-1]) dp[i][j]=1+dp[i-1][j-1];
                else dp[i][j]=min(dp[i-1][j],dp[i][j-1])+1;
            }
        }

        string res="";
        int i=m,j=n;
        while(i>0 && j>0){
            if(str1[i-1]==str2[j-1]){
                res+=str1[i-1];
                i--; j--;
            } 
            else if(dp[i-1][j]<dp[i][j-1]){
                res+=str1[i-1]; i--;
            }
            else{
                res+=str2[j-1]; j--;
            }
        }
        while(i){
            res+=str1[i-1];
            i--;
        }
        while(j){
            res+=str2[j-1];
            j--;
        }
        reverse(res.begin(),res.end());
        return res;
    }
};