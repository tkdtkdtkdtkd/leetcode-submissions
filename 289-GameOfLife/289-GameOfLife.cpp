// Last updated: 12/25/2026, 4:12:01 PM
class Solution {
public:
    void gameOfLife(vector<vector<int>>& board) {
        int m=board.size(),n=board[0].size();
        int dirs[8][2]={{-1,-1},{-1,0},{-1,1},{0,-1},{0,1},{1,-1},{1,0},{1,1}};
        for(int r=0;r<m;r++){
            for(int c=0;c<n;c++){
                int liveNeighbours=0;
                for(auto &dir:dirs){
                    int nr=r+dir[0],nc=c+dir[1];
                    if(nr>=0 && nr<m && nc>=0 && nc<n){
                        if(board[nr][nc]==1 || board[nr][nc]==2) liveNeighbours++;
                    }
                }
                if(board[r][c]==1 && (liveNeighbours<2 || liveNeighbours>3)) board[r][c]=2;
                if(board[r][c]==0 && liveNeighbours==3) board[r][c]=3;
            }
        }
        for(int r=0;r<m;r++){
            for(int c=0;c<n;c++){
                if(board[r][c]==2) board[r][c]=0;
                if(board[r][c]==3) board[r][c]=1;
            }
        }
    }
};