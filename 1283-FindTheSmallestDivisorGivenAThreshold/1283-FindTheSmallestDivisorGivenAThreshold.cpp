// Last updated: 12/25/2026, 4:07:58 PM
class Solution {
public:

    long long helper(vector<int>&nums,int divisor){
        long long ans=0;
        for(auto num:nums){
            ans+=(num+divisor-1)/divisor;
        }
        return ans;
    }

    int smallestDivisor(vector<int>& nums, int threshold) {
        int low=1,high=*max_element(nums.begin(),nums.end());
        int ans=high;
        while(low<=high){
            int mid=(low+high)/2;
            long long val=helper(nums,mid);
            if(val<=threshold){
                ans=mid;
                high=mid-1;
            }
            else low=mid+1;
        }
        return ans;
    }
};