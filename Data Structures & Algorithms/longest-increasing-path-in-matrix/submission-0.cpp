class Solution
{
public:
    vector<pair<int, int>> dir = {{0, 1}, {1, 0}, {-1, 0}, {0, -1}};

    int longestIncreasingPath(vector<vector<int>> &matrix)
    {

        int m = matrix.size(), n = matrix[0].size();

        vector<vector<int>>dp(m,vector<int>(n,-1));

        function<int(int, int)> dfs = [&](int i, int j) -> int
        {
            if(dp[i][j]!=-1) return dp[i][j];
            int maxPath = 1;
            for (auto [x, y] : dir)
            {
                int nx = x + i, ny = y + j;
                if (nx >= 0 && nx < m && ny >= 0 && ny < n && matrix[nx][ny] > matrix[i][j])
                    maxPath = max(maxPath, 1 + dfs(nx, ny));
            }
            return dp[i][j]=maxPath;
        };

        int res = -1e9;

        for (int i = 0; i < m; i++)
        {
            for (int j = 0; j < n; j++)
            {
                res = max(res, dfs(i, j));
            }
        }

        return res;
    }
};
