// Last updated: 12/25/2026, 4:18:50 PM
class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        set<int>st(nums.begin(),nums.end());
        int k=st.size();
        vector<int>newnum(st.begin(),st.end());
        nums=newnum;
        return k;
    }
};