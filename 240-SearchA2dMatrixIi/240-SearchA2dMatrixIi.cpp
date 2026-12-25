// Last updated: 12/25/2026, 4:12:18 PM
class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int ROWS = matrix.size(), COLS = matrix[0].size();
        int col=0,row=ROWS-1;
        while(col<COLS && row>=0){
            if(matrix[row][col]==target) return true;
            else if(matrix[row][col]<target) col++;
            else row--;
        }
        return false;
    }
};