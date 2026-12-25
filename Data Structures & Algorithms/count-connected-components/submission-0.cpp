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

    bool UnionBySize(int a,int b){
        int pa=find(a),pb=find(b);
        if(pa==pb) return false;
        if(size[pa]>=size[pb]){
            parent[pb]=parent[pa];
            size[pa]+=size[pb];
        }
        else{
            parent[pa]=parent[pb];
            size[pb]+=size[pa];
        }
        return true;
    }
};

class Solution {
public:
    int countComponents(int n, vector<vector<int>>& edges) {
        DSU dsu(n);
        int ans=n;
        for(auto &edge:edges){
            if(dsu.UnionBySize(edge[0],edge[1])) ans--;
        }
        return ans;
    }
};
