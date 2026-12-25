// Last updated: 12/25/2026, 4:12:23 PM
class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        int n=nums.size();
        if(n==2) return {nums[1],nums[0]};
        vector<int>pre(n,1),suff(n,1);
        pre[0]=nums[0];
        for(int i=1;i<n;i++){
            pre[i]=pre[i-1]*nums[i];
        }
        suff[n-1]=nums[n-1];
        for(int i=n-2;i>=0;i--){
            suff[i]=suff[i+1]*nums[i];
        }
        vector<int>ans;
        ans.push_back(suff[1]);
        for(int i=1;i<n-1;i++){
            ans.push_back(pre[i-1]*suff[i+1]);
        }
        ans.push_back(pre[n-2]);
        return ans;
    }
};