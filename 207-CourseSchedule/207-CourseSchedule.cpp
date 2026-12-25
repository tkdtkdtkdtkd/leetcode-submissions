// Last updated: 12/25/2026, 4:13:14 PM
class Solution {
public:
    bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
        int V=numCourses;
        vector<vector<int>> graph(numCourses);
        for (auto& it : prerequisites) {
            int u = it[0], v = it[1];
            graph[v].push_back(u);
        }
        vector<int>inDegree(V,0);
        for(auto &node:graph){
            for(auto it:node) inDegree[it]++;
        }
        queue<int>q;
        for(int i=0;i<numCourses;i++){
            if(inDegree[i]==0) q.push(i);
        }
        int cnt=0;
        while(!q.empty()){
            int node=q.front();
            q.pop();
            cnt++;
            for(auto adjNode:graph[node]){
                inDegree[adjNode]--;
                if(inDegree[adjNode]==0) q.push(adjNode);
            }
        }
        if(cnt==V) return true;;
        return false;
    }
};