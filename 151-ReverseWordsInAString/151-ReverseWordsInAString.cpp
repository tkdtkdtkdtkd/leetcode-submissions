// Last updated: 12/25/2026, 4:14:38 PM
class Solution {
public:
    string reverseWords(string s) {
        s+=" ";
        int n=s.size();
        string temp="",ans="";
        for(int i=0;i<n;i++){
            char ch=s[i];
            if(ch!=' '){
                temp+=ch;
            }
            else if(ch==' ' && !temp.empty()){
                if(!ans.empty()) ans=temp+" "+ans;
                else ans=temp;
                temp="";
            }
        }
        return ans;
    }
};