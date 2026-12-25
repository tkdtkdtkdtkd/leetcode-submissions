// Last updated: 12/25/2026, 4:17:25 PM
class Solution {
public:

    int rowEnd,colEnd;
    int dx[2]={0,1};
    int dy[2]={1,0};

    bool valid(int row,int col){
        return (0<=row && row<=rowEnd && 0<=col && col<=colEnd);
    }

    int noOfPaths(int row,int col,vector<vector<int>>&dp){
        if(row==rowEnd || col==colEnd) return 1;
        if(dp[row][col]!=-1) return dp[row][col];
        int ans=0;
        for(int i=0;i<2;i++){
            int newRow=row+dy[i],newCol=col+dx[i];
            if(valid(newRow,newCol)) ans+=noOfPaths(newRow,newCol,dp);
        }
        return dp[row][col]=ans;
    }

    int uniquePaths(int m, int n) {
        rowEnd=m-1; 
        colEnd=n-1;
        vector<vector<int>>dp(m,vector<int>(n,0));
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(i==rowEnd || j==colEnd) dp[i][j]=1;
            }
        }
        for(int row=m-2;row>=0;row--){
            for(int col=n-2;col>=0;col--){
                for(int i=0;i<2;i++){
                    int newRow=row+dy[i],newCol=col+dx[i];
                    if(valid(newRow,newCol)) dp[row][col]+=dp[newRow][newCol];
                }
            }
        }
        return dp[0][0];
    }
};