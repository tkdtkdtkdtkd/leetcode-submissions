// Last updated: 12/25/2026, 4:17:51 PM
class Solution {
public:
    void solve(int col,vector<string>&board,vector<vector<string>>&ans,int n,vector<int>&leftRow,vector<int>&upperDiag,vector<int>&lowerDiag){
        if(col==n){
            ans.push_back(board);
            return;
        }
        for(int row=0;row<n;row++){
            if(leftRow[row]==0 && upperDiag[n-1+col-row]==0 && lowerDiag[col+row]==0){
                board[row][col]='Q';
                leftRow[row]=1; upperDiag[n-1+col-row]=1; lowerDiag[col+row]=1;
                solve(col+1,board,ans,n,leftRow,upperDiag,lowerDiag);
                board[row][col]='.';
                leftRow[row]=0; upperDiag[n-1+col-row]=0; lowerDiag[col+row]=0;
            }
        }
    }

    vector<vector<string>> solveNQueens(int n) {
        vector<string>board;
        for(int i=0;i<n;i++){
            string s;
            for(int j=0;j<n;j++) s.push_back('.');
            board.push_back(s);
        }
        vector<vector<string>>ans;
        vector<int>leftRow(n,0),upperDiag(2*n-1,0),lowerDiag(2*n-1,0);
        solve(0,board,ans,n,leftRow,upperDiag,lowerDiag);
        return ans;
    }
};