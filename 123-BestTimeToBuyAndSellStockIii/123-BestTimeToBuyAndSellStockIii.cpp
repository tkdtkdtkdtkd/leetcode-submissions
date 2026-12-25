// Last updated: 12/25/2026, 4:15:47 PM
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n=prices.size();
        int k=2;
        if(n==0 || k==0) return 0;
        if(k>=n/2){
            int maxprofit=0;
            for(int i=1;i<n;i++){
                maxprofit+=max(0,prices[i]-prices[i-1]);
            }
            return maxprofit;
        }
        vector<int>buy(k+1,INT_MAX),profit(k+1,0);
        for(int price:prices){
            for(int j=1;j<=k;j++){
                buy[j]=min(buy[j],price-profit[j-1]);
                profit[j]=max(profit[j],price-buy[j]);
            }
        }
        return profit[k];
    }
};