// Last updated: 12/25/2026, 4:10:48 PM
class Solution {
public:
    vector<vector<int>> updateMatrix(vector<vector<int>>& mat) {
        int level = 0;
        queue<pair<int, int>> q;
        int ROWS = mat.size(), COLS = mat[0].size();
        vector<vector<int>>dist(ROWS,vector<int>(COLS,-1));
        for (int i = 0; i < ROWS; i++) {
            for (int j = 0; j < COLS; j++) {
                if (mat[i][j] == 0){
                    q.push({i, j});
                    dist[i][j]=0;
                }   
            }
        }
        
        int dx[]={0,0,-1,1};
        int dy[]={-1,1,0,0};
        while (!q.empty()) {
            int i = q.front().first, j = q.front().second; q.pop();
            for(int k=0;k<4;k++){
                int ni=i+dx[k],nj=j+dy[k];
                if(0<=ni && ni<ROWS && 0<=nj && nj<COLS && dist[ni][nj]==-1){
                    dist[ni][nj]=dist[i][j]+1;
                    q.push({ni,nj});
                }
            }
        }
        return dist;
    }
};