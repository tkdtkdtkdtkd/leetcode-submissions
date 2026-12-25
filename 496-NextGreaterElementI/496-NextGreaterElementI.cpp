// Last updated: 12/25/2026, 4:10:58 PM
class Solution {
public:
    vector<int> nextGreaterElement(vector<int>& nums1, vector<int>& nums2) {
        unordered_map<int,int>mpp;
        stack<int>nums;
        int n=nums2.size();
        for(int i=n-1;i>=0;i--){
            while(!nums.empty() && nums.top()<=nums2[i]) nums.pop();
            if(nums.empty()) mpp[nums2[i]]=-1;
            else mpp[nums2[i]]=nums.top();
            nums.push(nums2[i]);
        }
        vector<int>ans;
        for(auto it:nums1) ans.push_back(mpp[it]);
        return ans;
    }
};