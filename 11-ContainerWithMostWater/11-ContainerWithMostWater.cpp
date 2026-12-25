// Last updated: 12/25/2026, 4:19:30 PM
class Solution {
public:
    int maxArea(vector<int>& height) {
        int n = height.size();
        //if(n==2) 
        int left = 0, right = n - 1, maxi = 0;
        while (left < right) {
            int area = min(height[left], height[right]) * (right - left);
            maxi = max(maxi, area);
            if (height[left] < height[right])
                left++;
            else if (height[left] > height[right])
                right--;
            else {
                left++;
                right--;
            }
        }
        return maxi;
    }
};