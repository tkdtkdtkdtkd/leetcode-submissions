// Last updated: 12/25/2026, 4:17:46 PM
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int n=nums.size();
        if(n==0) return 0;
        int sum=0,maxi=INT_MIN;
        for(auto num:nums){
            if(sum<0) sum=0;
            sum+=num;
            maxi=max(maxi,sum);
        }
        return maxi;
    }
};