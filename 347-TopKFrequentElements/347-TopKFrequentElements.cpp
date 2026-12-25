// Last updated: 12/25/2026, 4:11:40 PM
class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        map<int, int> mpp;
        for (auto num : nums)
            mpp[num]++;
        int n=nums.size();
        vector<vector<int>>freq_vec(n+1);
        for(auto&[num,freq]:mpp){
            freq_vec[freq].push_back(num);
        }
        vector<int>ans;
        for(int i=n;i>=1;i--){
            for(auto num:freq_vec[i]){
                ans.push_back(num);
            }
            if(ans.size()==k) break;
        }
        return ans;
    }
};