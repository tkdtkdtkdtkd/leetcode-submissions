// Last updated: 12/25/2026, 4:18:22 PM
class Solution {
public:
    string countAndSay(int n) {
        string s="1";
        if(n==1) return s;
        for(int i=2;i<=n;i++){
            string next="";
            for(int j=0;j<s.size();j++){
                int cnt=1;
                while(j+1<s.size() && s[j]==s[j+1]){
                    j++; cnt++;
                }
                next+=to_string(cnt);
                next+=s[j];
            }
            s=next;
        }
        return s;
    }
};