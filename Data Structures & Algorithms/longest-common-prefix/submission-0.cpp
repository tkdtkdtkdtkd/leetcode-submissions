class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        for(int i=1;i<strs.size();i++){
            int j=0;
            while(j<min(strs[0].size(),strs[i].size())){
                if(strs[0][j]!=strs[i][j]) break;
                j++;
            }
            strs[0]=strs[0].substr(0,j);
        }
        return strs[0];
    }
};