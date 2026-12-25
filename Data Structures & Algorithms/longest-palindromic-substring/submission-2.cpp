class Solution {
public:

    
    string longestPalindrome(string s) {
        string res="";
        int resLen=0,start=0;
        int n=s.size();
        for(int i=0;i<n;i++){
            int l=i,r=i;
            while(l>=0 && r<n && s[l]==s[r]){
                if(r-l+1>resLen){
                    resLen=r-l+1;
                    start=l;
                }
                l--; r++;
            }
            l=i,r=i+1;
            while(l>=0 && r<n && s[l]==s[r]){
                if(r-l+1>resLen){
                    resLen=r-l+1;
                    start=l;
                }
                l--; r++;
            }
        }
        return s.substr(start,resLen);
    }
};
