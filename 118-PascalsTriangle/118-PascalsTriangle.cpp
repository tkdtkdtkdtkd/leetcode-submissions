// Last updated: 12/25/2026, 4:15:59 PM
class Solution {
public:
    vector<vector<int>> generate(int numRows) {
        if(numRows==1) return {{1}};
        vector<vector<int>>ans;
        ans.push_back({1});
        for(int i=2;i<=numRows;i++){
            vector<int>temp(i,0);
            temp[0]=1;
            for(int j=1;j<i-1;j++) temp[j]=ans[i-2][j-1]+ans[i-2][j];
            temp[i-1]=1;
            ans.push_back(temp);
        }
        return ans;
    }
};