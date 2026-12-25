// Last updated: 12/25/2026, 4:10:57 PM
class Solution {
public:
    int findMaximizedCapital(int k, int w, vector<int>& profits, vector<int>& capital) {
        int n=capital.size();
        vector<pair<int,int>>projects(n);
        for(int i=0;i<n;i++){
            projects[i]={capital[i],profits[i]};
        }
        sort(projects.begin(),projects.end());
        priority_queue<int>maxprofit;
        int ptr=0;
        for(int i=0;i<k;i++){
            while(ptr<n && projects[ptr].first<=w){
                maxprofit.push(projects[ptr].second);
                ptr++;
            }
            if(maxprofit.empty()) break;
            w+=maxprofit.top();
            maxprofit.pop();
        }
        return w;
    }
};