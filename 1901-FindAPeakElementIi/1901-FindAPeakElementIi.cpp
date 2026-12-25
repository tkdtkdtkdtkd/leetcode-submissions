// Last updated: 12/25/2026, 4:06:30 PM
class Solution {
public:
    vector<int> findPeakGrid(vector<vector<int>>& mat) {
        int ROWS = mat.size(), COLS = mat[0].size();
        if (COLS == 1 && ROWS == 1)
            return {0, 0};
        int low=0,high=COLS-1;
        while(low<=high){
            int mid=(low+high)/2;
            int max_idx=0;
            for(int i=0;i<ROWS;i++){
                if(mat[max_idx][mid]<mat[i][mid]){
                    max_idx=i;
                }
            }
            int midval=mat[max_idx][mid];
            int l=-1,r=-1;
            if(mid+1<COLS) r=mat[max_idx][mid+1];
            if(mid-1>=0) l=mat[max_idx][mid-1];
            if(midval>l && midval>r) return {max_idx,mid};
            else if(r>midval) low=mid+1;
            else high=mid-1;
        }
        return {-1,-1};
    }
};