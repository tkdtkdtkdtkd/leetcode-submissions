// Last updated: 12/25/2026, 4:04:32 PM
class Solution {
public:
    int numOfUnplacedFruits(vector<int>& fruits, vector<int>& baskets) {
        int n=baskets.size();
        int unplaced=0;
        for(auto fruit:fruits){
            int i=0;
            while(i<n && baskets[i]<fruit) i++;
            if(i==n) unplaced++;
            else{
                baskets[i]=0;
            }
        }
        return unplaced;
    }
};