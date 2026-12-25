// Last updated: 12/25/2026, 4:18:20 PM
class Solution {
public:

    void finder(vector<int>&candidates,int idx,int target,vector<vector<int>>&ans,vector<int>&temp,int n){
        if(idx==n){
            if(target==0) ans.push_back(temp);
            return;
        }
        if(candidates[idx]<=target){
            temp.push_back(candidates[idx]);
            finder(candidates,idx,target-candidates[idx],ans,temp,n);
            temp.pop_back();
        }
        finder(candidates,idx+1,target,ans,temp,n);
    }

    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        vector<vector<int>>ans;
        vector<int>temp;
        int n=candidates.size();
        finder(candidates,0,target,ans,temp,n);
        return ans;
    }
};