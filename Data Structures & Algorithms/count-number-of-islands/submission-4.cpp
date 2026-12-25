class Solution {
public:
    int numIslands(vector<vector<char>>& grid) {
        
        int m=grid.size(),n=grid[0].size();
        vector<pair<int,int>>dir={{0,1},{1,0},{-1,0},{0,-1}};

        function<void(int,int)>bfs=[&](int i,int j)->void{
            queue<pair<int,int>>q;
            q.push({i,j});
            while(!q.empty()){
                int x=q.front().first;
                int y=q.front().second;
                grid[x][y]='0';
                q.pop();
                for(auto [dx,dy]:dir){
                    int ni=x+dy,nj=y+dx;
                    if(0<=ni && ni<m && 0<=nj && nj<n && grid[ni][nj]=='1'){
                        q.push({ni,nj});
                    }
                }
            }
        };

        int cnt=0;

        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(grid[i][j]=='1'){
                    cnt++;
                    bfs(i,j);
                }
            }
        }
        return cnt;
    }
};
