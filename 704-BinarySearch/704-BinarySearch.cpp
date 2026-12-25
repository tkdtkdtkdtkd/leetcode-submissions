// Last updated: 12/25/2026, 4:09:52 PM
class Solution {
public:

    int binarySearch(vector<int>&nums,int target,int low,int high){
        if(low>high) return -1;
        int mid=(low+high)/2;
        if(nums[mid]==target) return mid;
        else if(nums[mid]<target) return binarySearch(nums,target,mid+1,high);
        else return binarySearch(nums,target,low,mid-1);
    }

    int search(vector<int>& nums, int target) {
         return binarySearch(nums,target,0,nums.size()-1);
    }
};