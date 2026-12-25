// Last updated: 12/25/2026, 4:06:11 PM
class Solution {
public:
    bool divideArray(vector<int>& nums) {
        int n=nums.size();
        if(n%2) return false;
        sort(nums.begin(),nums.end());
        for(int i=0;i<n-1;i+=2){
            if(nums[i]!=nums[i+1]) return false;
        }
        return true;
    }
};