class Solution {
public:
    int maxProduct(vector<int>& nums) {
        int max_product=nums[0];
        int n=nums.size();
        if(n==1) return nums[0];
        int pre=1,suf=1;
        for(int i=0;i<n;i++){
            if(pre==0) pre=1;
            if(suf==0) suf=1;
            pre*=nums[i];
            suf*=nums[n-i-1];
            max_product=max(max_product,max(pre,suf));
        }
        return max_product;
    }
};
