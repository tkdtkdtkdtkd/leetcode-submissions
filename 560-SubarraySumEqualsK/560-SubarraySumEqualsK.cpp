// Last updated: 12/25/2026, 4:10:39 PM
class Solution {
public:
    int subarraySum(vector<int>& nums, int k) {
        map<int,int>mpp;
        int preSUM=0,cnt=0;
        mpp[0]=1;
        for(auto num:nums){
            preSUM+=num;
            cnt+=mpp[preSUM-k];
            mpp[preSUM]++;
        }
        return cnt;
    }
};