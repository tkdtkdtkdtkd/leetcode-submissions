// Last updated: 12/25/2026, 4:10:41 PM
class DSU{
public:    
    vector<int>parent,size;
    DSU(int n){
        parent.resize(n+1);
        size.resize(n+1);
        for(int i=0;i<=n;i++){
            parent[i]=i;
            size[i]=1;
        }
    }

    int find(int node){
        if(node!=parent[node]){
            parent[node]=find(parent[node]);
        }
        return parent[node];
    }

    int unionBySize(int a,int b){
        int pa=find(a),pb=find(b);
        if(pa==pb) return false;
        if(size[pa]>=size[pb]){
            parent[pb]=pa;
            size[pa]+=size[pb];
        }
        else{
            parent[pa]=pb;
            size[pb]+=size[pa];
        }
        return true;
    }
};

class Solution {
public:
    int findCircleNum(vector<vector<int>>& isConnected) {
        int n=isConnected.size();
        DSU dsu(n);
        vector<vector<int>>adj(n);
        int ans=n;
        for(int i=0;i<n;i++){
            for(int j=0;j<n;j++){
                if(isConnected[i][j]){
                    if(dsu.unionBySize(i,j)) ans--;
                }
            }
        }
        return ans;
    }
};