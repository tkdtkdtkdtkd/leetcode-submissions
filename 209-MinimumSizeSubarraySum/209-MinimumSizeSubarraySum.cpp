// Last updated: 12/25/2026, 4:13:05 PM
class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {
        int length=INT_MAX;
        int sum=0,i=0;
        for(int j=0;j<nums.size();j++){
            sum+=nums[j];
            while(sum>=target){
                length=min(length,j-i+1);
                sum-=nums[i++];
            }
        }
        return (length==INT_MAX)?0:length;
    }
};