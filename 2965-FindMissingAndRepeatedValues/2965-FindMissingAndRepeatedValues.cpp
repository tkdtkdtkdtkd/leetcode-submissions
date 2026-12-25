// Last updated: 12/25/2026, 4:05:19 PM
class Solution {
public:
    vector<int> findMissingAndRepeatedValues(vector<vector<int>>& grid) {
        int val = 0;
        int n = grid.size();
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++)
                val = val ^ grid[i][j];
        }
        for(int i=1;i<=n*n;i++) val=val^i;
        int x = 0, y = 0;
        int set_bit = val & ~(val - 1);
        for(int i=0;i<n;i++){
            for(int j=0;j<n;j++){
                if(set_bit & grid[i][j]) x=x^grid[i][j];
                else y=y^grid[i][j];
            }
        }
        for(int i=1;i<=n*n;i++){
            if(i & set_bit) x=x^i;
            else y=y^i;
        }
        for(int i=0;i<n;i++){
            for(int j=0;j<n;j++){
                if(grid[i][j]==x) return {x,y};
                else if(grid[i][j]==y) return {y,x};
            }
        }
        return {};
    }
};