// Last updated: 12/25/2026, 4:19:12 PM
class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        int n=strs.size();
        if(n==0) return "";
        if(n==1) return strs[0];
        string ans="";
        for(int i=0;i<strs[0].size();i++){
            char ch=strs[0][i];
            for(int j=1;j<n;j++){
                if(i>=strs[j].size() || strs[j][i]!=ch) return ans;
            }
            ans+=ch;
        }
        return ans;
    }
};