class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int,int>indices;
        for(int i=0;i<nums.size();i++){
            int diff=target-nums[i];
            if(indices.count(diff)) return {indices[diff],i};
            indices[nums[i]]=i;
        }
        return {};
    }
};
