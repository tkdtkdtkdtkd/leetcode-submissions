// Last updated: 12/25/2026, 4:19:33 PM
class Solution {
public:
    long reverse(int x) {
        long MAX=pow(2,31);
        long num=0;
        while(x!=0){
            num=num*10+(x%10);
            x/=10;
        }
        if((num>=(-1)*MAX)&&(num<=MAX-1)) return num;
        return 0;
    }
};