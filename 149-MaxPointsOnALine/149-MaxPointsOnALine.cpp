// Last updated: 12/25/2026, 4:14:41 PM
class Solution {
public:
    int maxPoints(vector<vector<int>>& points) {
        int n=points.size();
        int ans=1;
        for(int i=0;i<n;i++){
            map<double,int>slopes;
            for(int j=i+1;j<n;j++){
                double slope=INT_MAX;
                if(points[j][0]!=points[i][0]){
                    slope=(double)(points[j][1]-points[i][1])/(points[j][0]-points[i][0]);
                    if(slope==-0.0) slope=0.0;
                } 
                slopes[slope]++;
                ans=max(ans,slopes[slope]+1);
            }
        }
        return ans;
    }
};