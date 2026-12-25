// Last updated: 12/25/2026, 4:18:46 PM
class Solution {
public:

    vector<int>makeLPS(string s){
        int m=s.size();
        vector<int>lps(m,0);
        int len=0,i=1;
        while(i<m){
            if(s[i]==s[len]){
                len++;
                lps[i]=len;
                i++;
            }
            else{
                if(len!=0){
                    len=lps[len-1];
                }
                else{
                    lps[i]=0;
                    i++;
                }
            }
        }
        return lps;
    }

    int strStr(string haystack, string needle) {
        int i=0,j=0;
        int n=haystack.size(),m=needle.size();
        vector<int>lps=makeLPS(needle);
        while(i<n){
            if(haystack[i]==needle[j]){
                i++; j++;
            }
            if(j==m) return i-m;
            else if(i<n && haystack[i]!=needle[j]){
                if(j!=0) j=lps[j-1];
                else i++;
            }
        }
        return -1;
    }
};