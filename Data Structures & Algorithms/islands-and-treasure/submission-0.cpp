class Solution {
public:
    const int INF = 2147483647;
    vector<pair<int,int>> dir = {{0,1}, {1,0}, {-1,0}, {0,-1}};

    void islandsAndTreasure(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size();

        function<void(int,int)> dfs = [&](int i, int j) {
            for (auto [dx, dy] : dir) {
                int ni = i + dx, nj = j + dy;

                if (ni >= 0 && ni < m && nj >= 0 && nj < n && grid[ni][nj] != -1 && grid[ni][nj] != 0) {
                    if (grid[ni][nj] > grid[i][j] + 1) {
                        grid[ni][nj] = grid[i][j] + 1;
                        dfs(ni, nj);
                    }
                }
            }
        };

        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                if (grid[i][j] == 0) {
                    dfs(i, j);
                }
            }
        }
    }
};
