// Last updated: 12/25/2026, 4:18:04 PM
class Solution {
public:

    void finder(vector<int>&temp,vector<int>&nums,vector<vector<int>>&ans,vector<int>&status){
        if(temp.size()==nums.size()){
            ans.push_back(temp); return;
        }
        for(int i=0;i<nums.size();i++){
            if(status[i]){
                temp.push_back(nums[i]);
                status[i]=0;
                finder(temp,nums,ans,status);
                temp.pop_back();
                status[i]=1;
            }
        }
    }

    vector<vector<int>> permute(vector<int>& nums) {
        vector<int>status(nums.size(),1);
        vector<vector<int>>ans;
        vector<int>temp;
        finder(temp,nums,ans,status);
        return ans;
    }
};