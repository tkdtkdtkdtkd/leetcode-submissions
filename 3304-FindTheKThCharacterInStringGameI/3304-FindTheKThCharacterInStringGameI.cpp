// Last updated: 12/25/2026, 4:04:50 PM
using ll=long long;

class Solution {
public:
    char kthCharacter(int k) {
        ll curr_len=1;
        ll new_k=k;
        while(curr_len<k) curr_len*=2;
        int shift=0;
        while(curr_len>1){
            ll half_len=curr_len/2;
            if(new_k>half_len){
                new_k-=half_len;
                shift++;
            }
            curr_len=half_len;
        }
        return (char)('a'+(shift%26));
    }
};