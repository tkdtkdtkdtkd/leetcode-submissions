// Last updated: 12/25/2026, 4:12:05 PM
class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        int slow=nums[nums[0]],fast=nums[nums[nums[0]]];
        while(slow!=fast){
            slow=nums[slow];
            fast=nums[nums[fast]];
        }
        fast=nums[0];
        while(slow!=fast){
            slow=nums[slow];
            fast=nums[fast];
        }
        return fast;
    }
};