class Solution {
public:
    const int INF = 2147483647;
    vector<pair<int,int>> dir = {{0,1}, {1,0}, {-1,0}, {0,-1}};

    void islandsAndTreasure(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size();
        queue<pair<int,int>>q;

        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                if (grid[i][j] == 0) {
                    q.push({i,j});
                }
            }
        }

        while(!q.empty()){
            auto [x,y]=q.front();
            q.pop();
            for(auto [dx,dy]:dir){
                int nx=x+dx,ny=y+dy;
                if (nx >= 0 && nx < m && ny >= 0 && ny< n && grid[nx][ny] != -1 && grid[nx][ny] != 0){
                    if(grid[nx][ny]>1+grid[x][y]){
                        grid[nx][ny]=1+grid[x][y];
                        q.push({nx,ny});
                    }
                }
            }
        }
    }
};
