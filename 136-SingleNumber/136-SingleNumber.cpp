// Last updated: 12/25/2026, 4:15:25 PM
class Solution {
public:
    int singleNumber(vector<int>& nums) {
        int ans=0;
        for(int num:nums) ans=ans^num;
        return ans;
    }
};