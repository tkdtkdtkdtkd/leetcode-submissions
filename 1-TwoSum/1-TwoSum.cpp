// Last updated: 12/25/2026, 4:19:48 PM
class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int,int>mpp;
        for(int i=0;i<nums.size();i++){
            int comp=target-nums[i];
            if(mpp.count(comp)) return {i,mpp[comp]};
            mpp[nums[i]]=i;

        }
        return {};
    }
};