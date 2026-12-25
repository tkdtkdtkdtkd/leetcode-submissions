// Last updated: 12/25/2026, 4:04:45 PM
class Solution {
public:
    vector<vector<int>> sortMatrix(vector<vector<int>>& grid) {
        int n=grid.size();
        if(n==1) return grid;
        vector<vector<int>>bottom_left,top_right;
        for(int row=0;row<n;row++){
            int i=row,j=0;
            vector<int>temp;
            while(i<n && j<n){
                temp.push_back(grid[i][j]);
                i++; j++;
            }
            sort(temp.begin(),temp.end());
            reverse(temp.begin(),temp.end());
            bottom_left.push_back(temp);
        }
        for(int col=1;col<n;col++){
            int i=0,j=col;
            vector<int>temp;
            while(i<n && j<n){
                temp.push_back(grid[i][j]);
                i++; j++;
            }
            sort(temp.begin(),temp.end());
            top_right.push_back(temp);
        }
        for(int row=0;row<n;row++){
            int i=row,j=0;
            while(i<n && j<n){
                grid[i][j]=bottom_left[row][j];
                i++; j++;
            }
        }
        for(int col=1;col<n;col++){
            int i=0,j=col;
            while(i<n && j<n){
                grid[i][j]=top_right[col-1][i];
                i++; j++;
            }
        }
        return grid;
    }
};