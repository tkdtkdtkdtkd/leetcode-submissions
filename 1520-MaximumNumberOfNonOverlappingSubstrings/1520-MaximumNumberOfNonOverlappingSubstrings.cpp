// Last updated: 12/25/2026, 4:07:21 PM
class Solution {
public:

    void dfs1(int node,vector<vector<int>>&adj,vector<int>&vis,stack<int>&st){
        vis[node]=1;
        for(auto adjNode:adj[node]){
            if(!vis[adjNode]) dfs1(adjNode,adj,vis,st);
        }
        st.push(node);
    }

    void dfs2(int node,vector<vector<int>>&adjT,vector<int>&vis,vector<int>&comp){
        vis[node]=1;
        comp.push_back(node);
        for(auto adjNode:adjT[node]){
            if(!vis[adjNode]) dfs2(adjNode,adjT,vis,comp);
        }
    }

    vector<string> maxNumOfSubstrings(string s) {
        int n=s.size();
        vector<int>first(26,n),last(26,-1);

        for(int i=0;i<n;i++){
            int c=s[i]-'a';
            first[c]=min(first[c],i);
            last[c]=max(last[c],i);
        }

        vector<vector<int>>adj(26);

        for(int c=0;c<26;c++){
            if(first[c]>last[c]) continue;
            int l=first[c],r=last[c];
            for(int i=l;i<=r;i++){
                int d=s[i]-'a';
                if(c!=d) adj[c].push_back(d);
            }
        }

        stack<int>st;
        vector<int>vis(26,0);

        for(int c=0;c<26;c++){
            if(!vis[c] && first[c]<=last[c]) dfs1(c,adj,vis,st);
        }

        vector<vector<int>>adjT(26);

        for(int c=0;c<26;c++){
            vis[c]=0;
            for(auto adjNode:adj[c]) adjT[adjNode].push_back(c);
        }

        vector<vector<int>>sccs;

        while(!st.empty()){
            int node=st.top();
            st.pop();
            if(!vis[node]){
                vector<int>comp;
                dfs2(node,adjT,vis,comp);
                sccs.push_back(comp);
            }
        }

        vector<pair<int,int>>intervals;
        for(auto&comp:sccs){
            int l=n,r=-1;
            for(auto c:comp){
                l=min(l,first[c]);
                r=max(r,last[c]);
            }
            bool valid=true;
            for(int i=l;i<=r;i++){
                int c=s[i]-'a';
                if(first[c]<l || last[c]>r){
                    valid=false;
                    break;
                }
            }
            if(valid) intervals.push_back({l,r});
        }
        sort(intervals.begin(),intervals.end(),[](auto&a,auto&b){
            return a.second<b.second;
        });
        vector<string>ans;
        int end=-1;
        for(auto&[l,r]:intervals){
            if(l>end){
                ans.push_back(s.substr(l,r-l+1));
                end=r;
            }
        }
        return ans;
    }
};