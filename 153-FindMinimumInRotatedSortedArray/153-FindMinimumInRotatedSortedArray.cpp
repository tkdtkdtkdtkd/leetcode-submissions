// Last updated: 12/25/2026, 4:14:34 PM
class Solution {
public:
    int findMin(vector<int>& nums) {
        int low = 0, high = nums.size() - 1;
        
        while (low < high) {
            int mid = (low + high) / 2;
            if (nums[mid] > nums[high]) {
                // Min is in the right half
                low = mid + 1;
            } else {
                // Min is in the left half including mid
                high = mid;
            }
        }
        
        // At the end, low == high and points to the index of the min element
        return nums[low];
    }
};
