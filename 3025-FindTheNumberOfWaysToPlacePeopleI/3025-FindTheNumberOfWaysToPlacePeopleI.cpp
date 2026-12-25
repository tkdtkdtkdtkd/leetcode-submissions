// Last updated: 12/25/2026, 4:05:06 PM
class Solution {
public:

    bool static comparator(vector<int>&a,vector<int>&b){
        if(a[0]<b[0]) return true;
        else if(a[0]==b[0]) return a[1]>=b[1];
        else return false;
    }

    int numberOfPairs(vector<vector<int>>& points) {
        sort(points.begin(),points.end(),comparator);
        int cnt=0;
        int n=points.size();
        for(int i=0;i<n;i++){
            for(int j=i+1;j<n;j++){
                if(points[i][0]<=points[j][0] && points[i][1]>=points[j][1]){
                    bool found=false;
                    for(int k=i+1;k<j;k++){
                        if(points[i][0]<=points[k][0] && points[k][0]<=points[j][0] && points[j][1]<=points[k][1] && points[k][1]<=points[i][1]){
                            found=true;
                            break;
                        }
                    }
                    if(!found) cnt++;
                }
            }
        }
        return cnt;
    }
};