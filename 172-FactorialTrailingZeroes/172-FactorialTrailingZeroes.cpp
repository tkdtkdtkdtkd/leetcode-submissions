// Last updated: 12/25/2026, 4:14:14 PM
class Solution {
public:
    int trailingZeroes(int n) {
        int count=0;
        while(n>0){
            n/=5;
            count+=n;   
        }
        return count;
    }
};