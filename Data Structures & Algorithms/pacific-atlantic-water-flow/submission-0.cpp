class Solution {
public:

    vector<pair<int,int>>dir={{0,1},{1,0},{-1,0},{0,-1}};

    void dfs(int x,int y,vector<vector<int>>&ocean,vector<vector<int>>&heights){
        int m=heights.size(),n=heights[0].size();
        ocean[x][y]=1;
        for(auto [dx,dy]:dir){
            int nx=x+dx,ny=y+dy;
            if(0<=nx && nx<m && 0<=ny && ny<n && heights[nx][ny]>=heights[x][y] && !ocean[nx][ny]){
                dfs(nx,ny,ocean,heights);
            }
        }
    }

    vector<vector<int>> pacificAtlantic(vector<vector<int>>& heights) {
        int m=heights.size(),n=heights[0].size();
        vector<vector<int>> pacific(m,vector<int>(n,0)),atlantic(m,vector<int>(n,0));
        for(int i=0;i<m;i++){
            int x=i,y=0;
            if(!pacific[x][y]) dfs(x,y,pacific,heights);
        }
        for(int j=1;j<n;j++){
            int x=0,y=j;
            if(!pacific[x][y]) dfs(x,y,pacific,heights);
        }
        for(int j=0;j<n;j++){
            int x=m-1,y=j;
            if(!atlantic[x][y]) dfs(x,y,atlantic,heights);
        }
        for(int i=0;i<m-1;i++){
            int x=i,y=n-1;
            if(!atlantic[x][y]) dfs(x,y,atlantic,heights);
        }
        vector<vector<int>>ans;
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(pacific[i][j] && atlantic[i][j]) ans.push_back({i,j});
            }
        }
        return ans;
    }
};
