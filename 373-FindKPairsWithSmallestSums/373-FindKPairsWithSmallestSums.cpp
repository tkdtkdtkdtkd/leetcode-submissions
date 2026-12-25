// Last updated: 12/25/2026, 4:11:36 PM
class Solution {
public:
    vector<vector<int>> kSmallestPairs(vector<int>& nums1, vector<int>& nums2, int k) {
        priority_queue<tuple<int,int,int>,vector<tuple<int,int,int>>,greater<tuple<int,int,int>>>minHeap;
        vector<vector<int>>ans;
        int n1=nums1.size(),n2=nums2.size();
        for(int i=0;i<min(n1,k);i++){
            minHeap.push({nums1[i]+nums2[0],i,0});
        }
        while(k-->0 && !minHeap.empty()){
            auto [sum,i,j]=minHeap.top();
            minHeap.pop();
            ans.push_back({nums1[i],nums2[j]});
            if(j+1<n2) minHeap.push({nums1[i]+nums2[j+1],i,j+1});
        }
        return ans;
    }
};