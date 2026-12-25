// Last updated: 12/25/2026, 4:11:32 PM
class Solution {
public:
    bool canConstruct(string ransomNote, string magazine) {
        int nr=ransomNote.size(),nm=magazine.size();
        if(nr>nm) return false;
        int count[26]={0};
        for(char c:magazine) count[c-'a']++;
        for(char c:ransomNote){
            count[c-'a']--;
            if(count[c-'a']<0) return false;
        }
        return true;
    }
};