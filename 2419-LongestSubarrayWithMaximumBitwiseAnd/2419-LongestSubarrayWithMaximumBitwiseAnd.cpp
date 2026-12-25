// Last updated: 12/25/2026, 4:05:52 PM
class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int maxNum=*max_element(nums.begin(),nums.end());
        int cnt=0,maxcnt=1;
        for(auto num:nums){
            if(num==maxNum){
                cnt++;
                maxcnt=max(maxcnt,cnt);
            }
            else cnt=0;
        }
        return maxcnt;
    }
};