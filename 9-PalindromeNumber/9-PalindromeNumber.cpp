// Last updated: 12/25/2026, 4:19:25 PM
using ll=long long;

class Solution {
public:
    bool isPalindrome(int x) {
        if(x<0) return false;
        ll reverse=0,temp=x;
        while(temp>0){
            reverse=reverse*10+(temp%10);
            temp/=10;
        }
        return (x==reverse);
    }
};