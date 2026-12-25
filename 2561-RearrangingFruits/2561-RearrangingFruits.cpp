// Last updated: 12/25/2026, 4:05:24 PM
class Solution {
public:
    long long minCost(vector<int>& basket1, vector<int>& basket2) {
        map<int,int>freq;
        for(auto fruit:basket1) freq[fruit]++;
        for(auto fruit:basket2) freq[fruit]--;
        vector<int>excess;
        int mini=1e9;
        for(auto [fruit,cnt]:freq){
            if(cnt%2) return -1;
            int half=abs(cnt)/2;
            while(half--) excess.push_back(fruit);
            mini=min(fruit,mini);
        }
        long long cost=0;
        for(int i=0;i<excess.size()/2;i++){
            cost+=min(excess[i],2*mini);
        }
        return cost;
    }
};