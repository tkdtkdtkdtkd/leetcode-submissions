// Last updated: 12/25/2026, 4:07:32 PM
class Solution {
public:
    int numSubseq(vector<int>& nums, int target) {
        const int MOD=1e9+7;
        int n=nums.size();
        sort(nums.begin(),nums.end());
        vector<int>powerOf2(n);
        powerOf2[0]=1;
        long long ans=0;
        for(int i=1;i<n;i++){
            powerOf2[i]=(powerOf2[i-1]*2)%MOD;
        }
        int left=0,right=n-1;
        while(left<=right){
            if(nums[left]+nums[right]<=target){
                ans=(ans+powerOf2[right-left])%MOD;
                left++;
            }
            else right--;
        }
        return (int)ans;
    }
};