// Last updated: 12/25/2026, 4:07:04 PM
class Solution {
public:
    int minimumEffortPath(vector<vector<int>>& heights) {
        int rows = heights.size(), cols = heights[0].size();
        vector<vector<int>> dist(rows, vector<int>(cols, INT_MAX));
        dist[0][0] = 0;
        priority_queue<pair<int, pair<int, int>>,
                       vector<pair<int, pair<int, int>>>,
                       greater<pair<int, pair<int, int>>>>
            pq;
        int dx[] = {0, 0, 1, -1};
        int dy[] = {-1, 1, 0, 0};
        pq.push({0, {0, 0}});
        while (!pq.empty()) {
            auto [effort, pos] = pq.top();
            pq.pop();
            int i = pos.first, j = pos.second;
            if(i==rows-1 && j==cols-1) return effort;
            if(effort>dist[i][j]) continue;
            for (int k = 0; k < 4; k++) {
                int ni = i + dx[k], nj = j + dy[k];
                if (0 <= ni && ni < rows && 0 <= nj && nj < cols) {
                    int new_effort=max(effort,abs(heights[ni][nj]-heights[i][j]));
                    if(new_effort<dist[ni][nj]){
                        dist[ni][nj]=new_effort;
                        pq.push({new_effort,{ni,nj}});
                    }
                }
            }
        }
        return -1;
    }
};