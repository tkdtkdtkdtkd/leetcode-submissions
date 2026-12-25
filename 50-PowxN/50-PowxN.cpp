// Last updated: 12/25/2026, 4:18:02 PM
class Solution {
public:
    double myPow(double x, int n) {
        long long N=n;
        if(N<0){
            x=1/x;
            N=-N;
        }
        double result=1.0;
        while(N>0){
            if(N%2) result*=x;
            x*=x;
            N/=2;
        }
        return result;
    }
};