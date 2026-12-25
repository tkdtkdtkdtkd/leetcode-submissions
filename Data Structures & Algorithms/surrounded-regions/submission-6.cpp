class DSU {
    vector<int> Parent, Size;

public:
    DSU(int n) {
        Parent.resize(n + 1);
        Size.resize(n + 1);
        for (int i = 0; i <= n; i++) {
            Parent[i] = i;
            Size[i] = 1;
        }
    }

    int find(int node) {
        if (Parent[node] != node) {
            Parent[node] = find(Parent[node]);
        }
        return Parent[node];
    }

    bool unionNodes(int u, int v) {
        int pu = find(u), pv = find(v);
        if (pu == pv) return false;
        if (Size[pu] >= Size[pv]) {
            Size[pu] += Size[pv];
            Parent[pv] = pu;
        } else {
            Size[pv] += Size[pu];
            Parent[pu] = pv;
        }
        return true;
    }

    bool connected(int u, int v) {
        return find(u) == find(v);
    }
};

class Solution {
public:

    vector<pair<int,int>>dir={{0,1},{1,0},{-1,0},{0,-1}};

    void solve(vector<vector<char>>& board) {
        int m=board.size(),n=board[0].size();

        DSU dsu(m*n+1);
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(board[i][j]!='O') continue;
                if(i==0 || i==m-1 || j==0 || j==n-1) dsu.unionNodes(m*n,i*n+j);
                else{
                    for(auto [dx,dy]:dir){
                        int nx=i+dx,ny=j+dy;
                        if(board[nx][ny]=='O'){
                            dsu.unionNodes(i*n+j,nx*n+ny);
                        }
                    }
                }
            }
        }

        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(!dsu.connected(m*n,i*n+j)) board[i][j]='X';
            }
        }
    }
};