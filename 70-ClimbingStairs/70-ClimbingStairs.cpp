// Last updated: 12/25/2026, 4:17:03 PM
class Solution {
public:
    int climbStairs(int n) {
        if(n<=2) return n;
        int prev1=1,prev2=2,curr=0;
        for(int i=3;i<=n;i++){
            curr=prev1+prev2;
            prev1=prev2;
            prev2=curr;
        }
        return curr;
    }
};