// Last updated: 12/25/2026, 4:13:42 PM
class Solution {
public:
    int rangeBitwiseAnd(int left, int right) {
        int shift_count=0;
        while(left<right){
            left>>=1; right>>=1;
            shift_count++;
        }
        return right<<shift_count;
    }
};