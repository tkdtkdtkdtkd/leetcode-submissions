// Last updated: 12/25/2026, 4:15:38 PM
class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        if(nums.empty()) return 0;
        int longest=1,cnt=0,lastSmaller=INT_MIN;
        sort(nums.begin(),nums.end());
        for(auto it:nums){
            if(it==lastSmaller+1){
                cnt++;
            }
            else if(it!=lastSmaller){
                cnt=1;
            }
            lastSmaller=it;
            longest=max(cnt,longest);
        }
        return longest;
    }
};