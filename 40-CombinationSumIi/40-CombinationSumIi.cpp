// Last updated: 12/25/2026, 4:18:16 PM
class Solution {
public:

    void finder(vector<int>&candidates,int idx,int target,vector<vector<int>>&ans,vector<int>&temp,int n){
        if(target==0){
            ans.push_back(temp);
            return;
        }
        for(int i=idx;i<n;i++){
            if(i>idx && candidates[i]==candidates[i-1]) continue;
            if(candidates[i]>target) break;
            temp.push_back(candidates[i]);
            finder(candidates,i+1,target-candidates[i],ans,temp,n);
            temp.pop_back();
        }
    }

    vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
        vector<vector<int>>ans;
        sort(candidates.begin(),candidates.end());
        vector<int>temp;
        int n=candidates.size();
        finder(candidates,0,target,ans,temp,n);
        return ans;
    }
};