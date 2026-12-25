// Last updated: 12/25/2026, 4:17:42 PM
#include <vector>

using namespace std;

class Solution {
public:
    vector<int> spiralOrder(vector<vector<int>>& matrix) {
        vector<int> result;
        int m = matrix.size(), n = matrix[0].size();
        
        int top = 0, bottom = m - 1;
        int left = 0, right = n - 1;

        while (top <= bottom && left <= right) {
            // 1. Traverse Right (across top row)
            for (int j = left; j <= right; j++) {
                result.push_back(matrix[top][j]);
            }
            top++; // Top row processed

            // 2. Traverse Down (down right column)
            for (int i = top; i <= bottom; i++) {
                result.push_back(matrix[i][right]);
            }
            right--; // Right column processed

            // 3. Traverse Left (across bottom row)
            // MUST check top <= bottom to prevent duplicate row traversal
            if (top <= bottom) {
                for (int j = right; j >= left; j--) {
                    result.push_back(matrix[bottom][j]);
                }
                bottom--; // Bottom row processed
            }

            // 4. Traverse Up (up left column)
            // MUST check left <= right to prevent duplicate column traversal
            if (left <= right) {
                for (int i = bottom; i >= top; i--) {
                    result.push_back(matrix[i][left]);
                }
                left++; // Left column processed
            }
        }

        return result;
    }
};
