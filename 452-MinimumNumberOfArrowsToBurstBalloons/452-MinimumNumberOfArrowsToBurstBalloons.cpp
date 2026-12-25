// Last updated: 12/25/2026, 4:11:10 PM
class Solution {
public:

    static bool compare_ends(vector<int>&a,vector<int>&b){
        return a[1]<b[1];
    } 

    int findMinArrowShots(vector<vector<int>>& points) {
        sort(points.begin(),points.end(),compare_ends);
        int n=points.size();
        if(n==1 || n==0) return n;
        int cnt=0,i=1,j=0;
        while(j<n){
            while(i<n && j<n && points[i][0]<=points[j][1]) i++;
            cnt++; j=i; i=j+1;
        }
        return cnt;
    }
};