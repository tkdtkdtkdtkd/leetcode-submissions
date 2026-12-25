// Last updated: 12/25/2026, 4:12:13 PM
class Solution {
public:
    bool isAnagram(string s, string t) {
        int ns=s.size(),nt=t.size();
        unordered_map<char,int>smap,tmap;
        for(auto c:s) smap[c]++;
        for(auto c:t) tmap[c]++;
        return smap==tmap;
    }
};