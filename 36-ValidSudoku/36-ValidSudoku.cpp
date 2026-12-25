// Last updated: 12/25/2026, 4:18:34 PM
class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        bool rows[9][9]={false};
        bool columns[9][9]={false};
        bool boxes[9][9]={false};
        for(int i=0;i<9;i++){
            for(int j=0;j<9;j++){
                if(board[i][j]=='.') continue;
                int n=board[i][j]-'1';
                int box_idx=(i/3)*3+j/3;
                if(rows[i][n] || columns[j][n] || boxes[box_idx][n]) return false;
                rows[i][n]=true;
                columns[j][n]=true;
                boxes[box_idx][n]=true;
            }
        }
        return true;
    }
};