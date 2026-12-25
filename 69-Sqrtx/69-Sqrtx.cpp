// Last updated: 12/25/2026, 4:17:07 PM
class Solution {
public:
    int mySqrt(int x) {
        if(x<2) return x;
        int low=1,high=x/2;
        int ans=1;
        while(low<=high){
            int mid=(low+high)/2;
            if(mid<=x/mid){
                ans=mid;
                low=mid+1;
            }
            else high=mid-1;
        }
        return ans;
    }
};