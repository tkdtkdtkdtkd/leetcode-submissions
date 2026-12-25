// Last updated: 12/25/2026, 4:09:39 PM
class Solution {
public:
    double soupServings(int n) {
        if (n >= 5000) return 1.0; // large n -> probability ~ 1

        int m = ceil(n / 25.0);
        vector<vector<double>> dp(m + 1, vector<double>(m + 1, 0.0));

        // Base cases
        dp[0][0] = 0.5; // both empty
        for (int j = 1; j <= m; j++) dp[0][j] = 1.0; // A empty first
        for (int i = 1; i <= m; i++) dp[i][0] = 0.0; // B empty first

        // Fill in increasing sum order
        for (int sum = 2; sum <= 2 * m; sum++) {
            for (int i = 1; i <= m; i++) {
                int j = sum - i;
                if (j < 1 || j > m) continue;

                dp[i][j] = 0.25 * (
                    dp[max(0, i - 4)][j] +
                    dp[max(0, i - 3)][max(0, j - 1)] +
                    dp[max(0, i - 2)][max(0, j - 2)] +
                    dp[max(0, i - 1)][max(0, j - 3)]
                );
            }
        }
        return dp[m][m];
    }
};
