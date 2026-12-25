// Last updated: 12/25/2026, 4:06:10 PM
class Solution {
public:
    int countHillValley(vector<int>& nums) {
        int n=nums.size();
        vector<int>temp;
        temp.push_back(nums[0]);
        for(int i=1;i<n;i++){
            if(nums[i]==nums[i-1]) continue;
            temp.push_back(nums[i]);
        }
        int i=1;
        int res=0;
        n=temp.size();
        while(i<n-1){
            if(temp[i-1]<temp[i] && temp[i]>temp[i+1]) res++;
            else if(temp[i-1]>temp[i] && temp[i]<temp[i+1]) res++;
            i++;
        }
        return res;
    }
};