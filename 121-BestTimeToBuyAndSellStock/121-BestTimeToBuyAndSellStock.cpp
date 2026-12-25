// Last updated: 12/25/2026, 4:15:50 PM
class Solution {
public:

    int maxProfit(vector<int>& prices) {
        int n=prices.size();
        int maxd=0;
        int minp=INT_MAX;
        for(int i=0;i<n;i++){
            minp=min(minp,prices[i]);
            maxd=max(maxd,prices[i]-minp);
        }
        return maxd;
    }
};