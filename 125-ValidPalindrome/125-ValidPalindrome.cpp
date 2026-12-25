// Last updated: 12/25/2026, 4:15:52 PM
class Solution {
public:

    bool check(int i,string &final){
        if(i>=final.length()/2) return true;
        if(final[i]!=final[final.length()-i-1]) return false;
        return check(i+1,final);
    }

    bool isPalindrome(string s) {
        string final="";
        for(char ch:s){
            if(isalnum(ch)) final+=tolower(ch);
        }
        return check(0,final);
    }
};