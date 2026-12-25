// Last updated: 12/25/2026, 4:19:28 PM
class Solution {
public:
    int myAtoi(string s) {
        int i=0,n=s.size(),sign=1;
        long long ans=0;
        while(i<n && s[i]==' ') i++;
        if(i<n && (s[i]=='-' || s[i]=='+')){
            if(s[i]=='-') sign=-1;
            i++;
        }
        while(i<n && isdigit(s[i])){
            int digit=s[i]-'0';
            if(sign==1 && (ans>INT_MAX/10 || (ans==INT_MAX/10 && digit>7))) return INT_MAX;
            if(sign==-1 && (ans>INT_MAX/10 || (ans==INT_MAX/10 && digit>8))) return INT_MIN;
            ans=ans*10+digit;
            i++;
        }
        return ans*sign;
    }
};