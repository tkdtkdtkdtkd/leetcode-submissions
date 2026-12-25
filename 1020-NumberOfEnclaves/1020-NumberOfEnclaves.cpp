// Last updated: 12/25/2026, 4:08:51 PM
class Solution {
public:
    int numEnclaves(vector<vector<int>>& grid) {
        int ROWS=grid.size(),COLS=grid[0].size();
        queue<pair<int,int>>q;
        for(int i=0;i<ROWS;i++){
            for(int j=0;j<COLS;j++){
                if((i==0 || j==0 || i==ROWS-1 || j==COLS-1) && grid[i][j]==1){
                    grid[i][j]=0;
                    q.push({i,j});
                }
            }
        }
        int dx[]={0,0,-1,1};
        int dy[]={-1,1,0,0};
        while(!q.empty()){
            int x=q.front().first,y=q.front().second; q.pop();
            for(int i=0;i<4;i++){
                int nx=x+dx[i],ny=y+dy[i];
                if(0<=nx && nx<ROWS && 0<=ny && ny<COLS && grid[nx][ny]==1){
                    grid[nx][ny]=0;
                    q.push({nx,ny});
                }
            }
        }
        int ans=0;
        for(int i=0;i<ROWS;i++){
            for(int j=0;j<COLS;j++){
                if(grid[i][j]==1) ans++;
            }
        }
        return ans;
    }
};