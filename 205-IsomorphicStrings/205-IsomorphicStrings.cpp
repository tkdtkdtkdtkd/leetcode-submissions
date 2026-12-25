// Last updated: 12/25/2026, 4:13:20 PM
class Solution {
public:
    bool isIsomorphic(string s, string t) {
        int smap[256]={0};
        int tmap[256]={0};

        for(int i=0;i<s.size();i++){
            char c1=s[i],c2=t[i];
            if((smap[c1] && smap[c1]!=c2) || (tmap[c2] && tmap[c2]!=c1)) return false;
            smap[c1]=c2;
            tmap[c2]=c1;
        }
        return true;
    }
};