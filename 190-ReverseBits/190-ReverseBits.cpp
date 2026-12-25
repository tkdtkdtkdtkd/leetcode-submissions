// Last updated: 12/25/2026, 4:13:59 PM
class Solution {
public:
    int reverseBits(int n) {
        int result=0;
        for(int i=0;i<32;i++){
            result*=2;
            result+=(n&1);
            n/=2;
        }
        return result;
    }
};