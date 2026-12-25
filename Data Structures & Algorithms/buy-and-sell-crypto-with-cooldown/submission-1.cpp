class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n = prices.size();
        int buy = -prices[0], sell = 0, cooldown = 0;

        for (int i = 1; i < n; ++i) {
            int prev_buy = buy;
            int prev_sell = sell;
            int prev_cooldown = cooldown;

            buy = max(prev_buy, prev_cooldown - prices[i]);
            sell = max(prev_sell, prev_buy + prices[i]);
            cooldown = max(prev_cooldown, prev_sell);
        }

        return max(sell, cooldown);
    }
};
