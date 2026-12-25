// Last updated: 12/25/2026, 4:08:58 PM
class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) {
        queue<pair<int, int>> rotten;
        int m = grid.size(), n = grid[0].size(), total = 0, cnt = 0, time = 0;
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] != 0)
                    total++;
                if (grid[i][j] == 2)
                    rotten.push({i, j});
            }
        }

        int dx[4] = {0, 0, 1, -1};
        int dy[4] = {1, -1, 0, 0};

        while (!rotten.empty()) {
            cnt += rotten.size();
            int k = rotten.size();
            while (k--) {
                int x = rotten.front().first, y = rotten.front().second;
                rotten.pop();
                for (int i = 0; i < 4; i++) {
                    int nx = x + dx[i], ny = y + dy[i];
                    if (0 <= nx && nx < m && 0 <= ny && ny < n &&
                        grid[nx][ny] == 1) {
                        rotten.push({nx, ny});
                        grid[nx][ny] = 2;
                    }
                }
            }
            if (!rotten.empty())
                time++;
        }
        return (total == cnt) ? time : -1;
    }
};