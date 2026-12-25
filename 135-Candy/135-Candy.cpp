// Last updated: 12/25/2026, 4:15:21 PM
class Solution {
public:
    int candy(vector<int>& ratings) {
        int n=ratings.size();
        if(n==0 || n==1) return n;
        vector<int>candies(n);
        candies[0]=1;
        for(int i=1;i<n;i++){
            if(ratings[i]>ratings[i-1]) candies[i]=candies[i-1]+1;
            else candies[i]=1;
        }
        for(int i=n-2;i>=0;i--){
            if(ratings[i]>ratings[i+1]) candies[i]=max(candies[i],candies[i+1]+1);
        }
        int totalNoOfCandies=accumulate(candies.begin(),candies.end(),0);
        return totalNoOfCandies;
    }
};