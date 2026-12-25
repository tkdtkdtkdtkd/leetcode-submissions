class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n=prices.size();
        vector<int>buy(n),cooldown(n),sell(n);
        buy[0]=-prices[0]; cooldown[0]=0; sell[0]=0;
        for(int i=1;i<n;i++){
            buy[i]=max(buy[i-1],cooldown[i-1]-prices[i]);
            cooldown[i]=max(sell[i-1],cooldown[i-1]);
            sell[i]=max(cooldown[i-1],buy[i-1]+prices[i]);
        }
        return max(cooldown[n-1],sell[n-1]);
    }
};
