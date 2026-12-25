// Last updated: 12/25/2026, 4:19:36 PM
class Solution {
public:
    string longestPalindrome(string s) {
        int start=0,maxlength=0;
        auto expand=[&](int l,int r){
            while(l>=0 && r<s.size() && s[l]==s[r]){
                l--; r++;
            }
            int currlen=(r-l-1);
            if(currlen>maxlength){
                maxlength=currlen;
                start=l+1;
            }
        };
        for(int i=0;i<s.size();i++){
            expand(i,i); expand(i,i+1);
        }
        return s.substr(start,maxlength);
    }
};