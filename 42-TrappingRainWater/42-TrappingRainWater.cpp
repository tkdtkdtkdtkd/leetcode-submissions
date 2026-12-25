// Last updated: 12/25/2026, 4:18:27 PM
class Solution {
public:
    int trap(vector<int>& height) {
        int n=height.size();
        int l=0,r=n-1,leftmax=0,rightmax=0,ans=0;
        while(l<=r){
            if(height[l]<=height[r]){
                if(leftmax>height[l]) ans+=leftmax-height[l];
                else leftmax=height[l];
                l++;
            }
            else{
                if(rightmax>height[r]) ans+=rightmax-height[r];
                else rightmax=height[r];
                r--;
            }
        }
        return ans;
    }
};