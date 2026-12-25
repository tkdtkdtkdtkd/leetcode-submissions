// Last updated: 12/25/2026, 4:08:39 PM
class Solution {
public:
    int shortestPathBinaryMatrix(vector<vector<int>>& grid) {
        int n = grid.size();
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1)
            return -1;
        int dx[] = {0, 0, 1, 1, 1, -1, -1, -1};
        int dy[] = {1, -1, 0, 1, -1, 0, 1, -1};
        vector<int> dist(n * n, -1);
        dist[0] = 1;
        queue<pair<int, int>> q;
        q.push({0, 0});
        while (!q.empty()) {
            int x = q.front().first, y = q.front().second;
            q.pop();
            int id = x * n + y;
            for (int i = 0; i < 8; i++) {
                int nx = x + dx[i], ny = y + dy[i];
                int nid = nx * n + ny;
                if (0 <= nx && nx < n && 0 <= ny && ny < n &&
                    grid[nx][ny] == 0 && dist[nid] == -1) {
                    dist[nid] = 1 + dist[id];
                    q.push({nx, ny});
                }
            }
        }
        return dist[n * n - 1];
    }
};