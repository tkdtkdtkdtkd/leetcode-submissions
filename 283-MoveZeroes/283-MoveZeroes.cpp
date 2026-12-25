// Last updated: 12/25/2026, 4:12:06 PM
class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        int n=nums.size();
        int idx=0;
        for(int i=0;i<n;i++){
            if(nums[i]!=0) nums[idx++]=nums[i];
        }
        for(int i=idx;i<n;i++){
            nums[i]=0;
        }
    }
};