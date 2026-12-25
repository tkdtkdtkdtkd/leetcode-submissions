class Solution {
public:
    bool canPartition(vector<int>& nums) {
        int sum=accumulate(nums.begin(),nums.end(),0);
        if(sum%2) return false;
        sum/=2;
        int n=nums.size();
        vector<bool>prev(sum+1,false);
        vector<bool>curr(sum+1,false);
        prev[0]=true;
        
        for(int i=1;i<=n;i++){
            for(int target=1;target<=sum;target++){
                if(target-nums[i-1]>=0){
                    curr[target]=prev[target] || prev[target-nums[i-1]];
                }
                else curr[target]=prev[target];
            }
            prev=curr;
        }
        return prev[sum];
    }
};
