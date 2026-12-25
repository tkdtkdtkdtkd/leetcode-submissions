// Last updated: 12/25/2026, 4:13:01 PM
class Solution {
public:
    vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
        vector<int>inDegree(numCourses,0);
        vector<vector<int>>graph(numCourses);
        for(auto &v:prerequisites){
            int a=v[0],b=v[1];
            inDegree[a]++;
            graph[b].push_back(a);
        }
        queue<int>q;
        for(int i=0;i<numCourses;i++){
            if(inDegree[i]==0) q.push(i);
        }
        vector<int>ans;
        while(!q.empty()){
            int node=q.front(); q.pop();
            ans.push_back(node);
            for(auto adjNode:graph[node]){
                inDegree[adjNode]--;
                if(inDegree[adjNode]==0) q.push(adjNode);
            }
        }
        if(ans.size()==numCourses) return ans;
        else return {};
    }
};