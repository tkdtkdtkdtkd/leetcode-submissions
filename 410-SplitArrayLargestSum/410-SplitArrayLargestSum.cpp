// Last updated: 12/25/2026, 4:11:27 PM
class Solution {
public:
    using ll = long long;

    int splitArray(vector<int>& nums, int k) {
        int n = nums.size();

        // dp[i][p] = min largest sum when splitting first i elements into p parts
        vector<vector<ll>> dp(n + 1, vector<ll>(k + 1, INT_MAX));
        dp[0][0] = 0;

        // prefixSum[i] = sum of nums[0 to i-1]
        vector<ll> prefixSum(n + 1, 0);
        for (int i = 1; i <= n; i++)
            prefixSum[i] = prefixSum[i - 1] + nums[i - 1];

        for (int i = 1; i <= n; i++) {
            for (int p = 1; p <= k && p <= i; p++) {
                for (int j = p - 1; j <= i - 1; j++) {
                    ll currentSubarraySum = prefixSum[i] - prefixSum[j];
                    if (dp[j][p - 1] != INT_MAX) {
                        ll largestSumInThisSplit = max(currentSubarraySum, dp[j][p - 1]);
                        dp[i][p] = min(dp[i][p], largestSumInThisSplit);
                    }
                }
            }
        }

        return (int)dp[n][k];
    }
};
