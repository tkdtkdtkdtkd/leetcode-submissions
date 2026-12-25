class Solution {
public:
    int maxAreaOfIsland(vector<vector<int>>& grid) {
        
        int m=grid.size(),n=grid[0].size();
        vector<pair<int,int>>dir={{0,1},{1,0},{-1,0},{0,-1}};

        function<int(int,int)>bfs=[&](int i,int j)->int{
            queue<pair<int,int>>q;
            grid[i][j]=0;
            q.push({i,j});
            int area=0;
            while(!q.empty()){
                int x=q.front().first;
                int y=q.front().second;
                q.pop();
                area++;
                for(auto [dx,dy]:dir){
                    int ni=x+dy,nj=y+dx;
                    if(0<=ni && ni<m && 0<=nj && nj<n && grid[ni][nj]==1){
                        grid[ni][nj]=0;
                        q.push({ni,nj});
                    }
                }
            }
            return area;
        };

        int area=0;

        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(grid[i][j]==1){
                    area=max(bfs(i,j),area);
                }
            }
        }
        return area;
    }
};
