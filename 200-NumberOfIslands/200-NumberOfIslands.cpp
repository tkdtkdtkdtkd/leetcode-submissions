// Last updated: 12/25/2026, 4:13:35 PM
class Solution {
public:

    int dx[4]={0,0,-1,1};
    int dy[4]={1,-1,0,0};

    void dfs(int i,int j,vector<vector<int>>&vis,int m,int n,vector<vector<char>>& grid){
        vis[i][j]=1;
        for(int k=0;k<4;k++){
            int nx=i+dx[k],ny=j+dy[k];
            if(0<=nx && nx<m && 0<=ny && ny<n && grid[nx][ny]=='1' && !vis[nx][ny]){
                dfs(nx,ny,vis,m,n,grid);
            } 
        }
    }

    int numIslands(vector<vector<char>>& grid) {
        int m=grid.size(),n=grid[0].size();
        vector<vector<int>>vis(m,vector<int>(n,0));
        int cnt=0;
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(!vis[i][j] && grid[i][j]=='1'){
                    cnt++;
                    dfs(i,j,vis,m,n,grid);
                }
            }
        }
        return cnt;
    }
};