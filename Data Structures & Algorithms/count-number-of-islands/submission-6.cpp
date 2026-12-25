class DSU{
    vector<int>parent,size;
public:
    DSU(int n){
        parent.resize(n+1);
        size.resize(n+1);
        for(int i=0;i<=n;i++){
            parent[i]=i;
            size[i]=1;
        }
    }

    int find(int node){
        if(node!=parent[node]) parent[node]=find(parent[node]);
        return parent[node];
    }

    bool unionBySize(int u,int v){
        int pu=find(u),pv=find(v);
        if(pu==pv) return false;
        if(size[pv]>=size[pu]){
            parent[pu]=pv;
            size[pv]+=size[pu];
        }
        else{
            parent[pv]=pu;
            size[pu]+=size[pv];
        }
        return true;
    }
};    

class Solution {
public:
    int numIslands(vector<vector<char>>& grid) {
        int m=grid.size(),n=grid[0].size();
        DSU dsu(n*m);

        int islands=0;
        vector<pair<int,int>>dir={{0,1},{1,0},{-1,0},{0,-1}};

        function<int(int,int)>index=[&](int i,int j)->int{
            return i*n+j;
        };

        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(grid[i][j]=='1'){
                    islands++;
                    for(auto [dx,dy]:dir){
                        int ni=i+dy,nj=j+dx;
                        if(0<=ni && ni<m && 0<=nj && nj<n && grid[ni][nj]=='1'){
                            if(dsu.unionBySize(index(i,j),index(ni,nj))) islands--;
                        }
                    }
                }
            }
        }
        return islands;
    }
};
