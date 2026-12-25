class Solution {
public:

    vector<pair<int,int>>dir={{0,1},{1,0},{-1,0},{0,-1}};

    int orangesRotting(vector<vector<int>>& grid) {
        int m=grid.size(),n=grid[0].size();
        int fresh_cnt=0;
        queue<pair<int,int>>q;

        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(grid[i][j]==2) q.push({i,j});
                if(grid[i][j]==1) fresh_cnt++;
            }
        }
        int minutes=0;

        while(!q.empty() && fresh_cnt>0){
            int size=q.size();
            for(int i=0;i<size;i++){
                auto [x,y]=q.front();
                q.pop();
                for(auto [dx,dy]:dir){
                    int nx=x+dx,ny=y+dy;
                    if(0<=nx && nx<m && 0<=ny && ny<n && grid[nx][ny]==1){
                        fresh_cnt--;
                        grid[nx][ny]=2;
                        q.push({nx,ny});
                    }
                }
            }
            minutes++;
        }
        return fresh_cnt==0? minutes : -1;
    }
};
