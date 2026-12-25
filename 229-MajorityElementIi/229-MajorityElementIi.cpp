// Last updated: 12/25/2026, 4:12:42 PM
class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) {
        int n=nums.size();
        int ct1=0,ct2=0,ele1=INT_MIN,ele2=INT_MIN;
        for(auto x:nums){
            if(x==ele1) ct1++;
            else if(x==ele2) ct2++;
            else if(ct1==0 && x!=ele2){
                ct1++;
                ele1=x;
            }
            else if(ct2==0 && x!=ele1){
                ct2++;
                ele2=x;
            }
            else{
                ct1--; ct2--;
            }
        }
        ct1=0; ct2=0;
        for(auto x:nums){
            if(x==ele1) ct1++;
            if(x==ele2) ct2++;
        }
        vector<int>ans;
        if(ct1>n/3) ans.push_back(ele1);
        if(ct2>n/3) ans.push_back(ele2);
        return ans;
    }
};