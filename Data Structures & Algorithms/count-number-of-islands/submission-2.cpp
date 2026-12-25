class Solution {
public:
    int numIslands(vector<vector<char>>& grid) {
        
        int m=grid.size(),n=grid[0].size();
        vector<vector<int>>vis(m,vector<int>(n,0));
        vector<pair<int,int>>dir={{0,1},{1,0},{-1,0},{0,-1}};

        function<void(int,int)>dfs=[&](int i,int j)->void{
            vis[i][j]=1;
            for(auto [dx,dy]:dir){
                int ni=i+dy,nj=j+dx;
                if(0<=ni && ni<m && 0<=nj && nj<n && !vis[ni][nj] && grid[ni][nj]=='1'){
                    dfs(ni,nj);
                }
            }
        };

        int cnt=0;

        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(!vis[i][j] && grid[i][j]=='1'){
                    cnt++;
                    dfs(i,j);
                }
            }
        }
        return cnt;
    }
};
