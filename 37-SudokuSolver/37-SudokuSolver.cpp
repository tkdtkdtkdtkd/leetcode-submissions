// Last updated: 12/25/2026, 4:18:25 PM
class Solution {
public:

    bool valid(int i, int j, char c,vector<vector<char>>& board){
        for(int k=0;k<9;k++) if(board[i][k]==c || board[k][j]==c) return false;
        int row_start=(i/3)*3,col_start=(j/3)*3;
        for(int row=row_start;row<row_start+3;row++){
            for(int col=col_start;col<col_start+3;col++){
                if(board[row][col]==c) return false;
            }
        }
        return true;
    }

    bool solver(vector<vector<char>>& board) {
        for(int i=0;i<9;i++){
            for(int j=0;j<9;j++){
                if(board[i][j]=='.'){
                    for(char c='1';c<='9';c++){
                        if(valid(i,j,c,board)){
                            board[i][j]=c;
                            if(solver(board)) return true;
                            board[i][j]='.';
                        }
                    }
                    return false;
                }
            }
        }
        return true;
    }

    void solveSudoku(vector<vector<char>>& board) {
        solver(board);
    }
};