// Last updated: 12/25/2026, 4:06:13 PM
class Solution {
public:
    vector<int> rearrangeArray(vector<int>& nums) {
        int n=nums.size();
        vector<int>ans(n,0);
        int pidx=0,nidx=1;
        for(int i=0;i<n;i++){
            if(nums[i]<0){
                ans[nidx]=nums[i];
                nidx+=2;
            }
            else{
                ans[pidx]=nums[i];
                pidx+=2;
            }
        }
        return ans;
    }
};