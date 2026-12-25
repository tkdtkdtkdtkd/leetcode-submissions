class Solution {
public:
    int maxAreaOfIsland(vector<vector<int>>& grid) {
        
        int m=grid.size(),n=grid[0].size();
        vector<pair<int,int>>dir={{0,1},{1,0},{-1,0},{0,-1}};

        function<int(int,int)>dfs=[&](int i,int j)->int{
            int area=1;
            for(auto [dx,dy]:dir){
                int ni=i+dy,nj=j+dx;
                if(0<=ni && ni<m && 0<=nj && nj<n && grid[ni][nj]==1){
                    grid[ni][nj]=0;
                    area+=dfs(ni,nj);
                }
            }
            return area;
        };

        int area=0;

        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(grid[i][j]==1){
                    grid[i][j]=0;
                    area=max(dfs(i,j),area);
                }
            }
        }
        return area;
    }
};
