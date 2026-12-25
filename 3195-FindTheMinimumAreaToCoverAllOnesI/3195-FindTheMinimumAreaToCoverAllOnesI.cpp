// Last updated: 12/25/2026, 4:04:53 PM
class Solution {
public:
    int minimumArea(vector<vector<int>>& grid) {
        int rows=grid.size(),cols=grid[0].size();
        int top_row=rows-1,bottom_row=0,left_col=cols-1,right_col=0;
        for(int i=0;i<rows;i++){
            for(int j=0;j<cols;j++){
                if(grid[i][j]==1){
                    top_row=min(i,top_row);
                    bottom_row=max(bottom_row,i);
                    left_col=min(j,left_col);
                    right_col=max(right_col,j);
                }
            }
        }
        return (bottom_row-top_row+1)*(right_col-left_col+1);
    }
};