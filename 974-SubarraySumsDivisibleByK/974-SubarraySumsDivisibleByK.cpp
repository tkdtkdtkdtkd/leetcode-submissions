// Last updated: 12/25/2026, 4:09:06 PM
class Solution {
public:
    int subarraysDivByK(vector<int>& nums, int k) {
        map<int,int>rem_mpp;
        int presum=0,cnt=0;
        rem_mpp[0]=1;
        for(auto num:nums){
            presum+=num;
            int rem=presum%k;
            if(rem<0) rem+=k;
            cnt+=rem_mpp[rem];
            rem_mpp[rem]++;
        }
        return cnt;
    }
};