// Last updated: 12/25/2026, 4:16:31 PM
class Solution {
public:

    void finder(vector<int>&nums,int n,set<vector<int>>&st,int idx,vector<int>&temp){
        if(idx==n){
            st.insert(temp); return;
        } 
        finder(nums,n,st,idx+1,temp);
        temp.push_back(nums[idx]);
        finder(nums,n,st,idx+1,temp);
        temp.pop_back();
    }

    vector<vector<int>> subsetsWithDup(vector<int>& nums) {
        sort(nums.begin(),nums.end());
        set<vector<int>>st;
        int n=nums.size();
        vector<int>temp;
        finder(nums,n,st,0,temp);
        vector<vector<int>>v(st.begin(),st.end());
        return v;
    }
};