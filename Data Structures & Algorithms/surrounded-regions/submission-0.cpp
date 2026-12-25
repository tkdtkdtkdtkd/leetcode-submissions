class Solution {
public:

    vector<pair<int,int>>dir={{0,1},{1,0},{-1,0},{0,-1}};

    void solve(vector<vector<char>>& board) {
        int m=board.size(),n=board[0].size();

        for(int i=0;i<m;i++){
            if(board[i][0]=='O') board[i][0]='S';
            if(board[i][n-1]=='O') board[i][n-1]='S';
        }
        for(int j=1;j<n-1;j++){
            if(board[0][j]=='O') board[0][j]='S';
            if(board[m-1][j]=='O') board[m-1][j]='S';
        }
        queue<pair<int,int>>q;

        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(board[i][j]=='S'){
                    q.push({i,j});
                }
            }
        }
        while(!q.empty()){
            auto [x,y]=q.front(); q.pop();
            for(auto [dx,dy]:dir){
                int nx=x+dx,ny=y+dy;
                if(0<=nx && nx<m && 0<=ny && ny<n && board[nx][ny]=='O'){
                    board[nx][ny]='S';
                    q.push({nx,ny});
                }
            }
        }
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(board[i][j]=='O') board[i][j]='X';
                if(board[i][j]=='S') board[i][j]='O';
            }
        }
    }
};
