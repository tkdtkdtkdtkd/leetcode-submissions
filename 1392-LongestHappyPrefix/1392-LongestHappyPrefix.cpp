// Last updated: 12/25/2026, 4:07:49 PM
class Solution {
public:

    vector<int>makeZ(string s){
        int n=s.size();
        vector<int>z(n,0);
        int l=0,r=0;
        for(int i=1;i<n;i++){
            if(i<=r){
                z[i]=min(z[i-l],r-i+1);
            }
            while(i+z[i]<n && s[z[i]]==s[i+z[i]]) z[i]++;
            if(i+z[i]-1>r){
                r=i+z[i]-1;
                l=i;
            }
        }
        return z;
    }

    string longestPrefix(string s) {
        int n=s.size();
        if(n<2) return "";
        vector<int>z=makeZ(s);
        for(int i=0;i<n;i++){
            if(i+z[i]==n) return s.substr(i);
        }
        return "";
    }
};