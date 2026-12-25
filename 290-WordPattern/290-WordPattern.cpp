// Last updated: 12/25/2026, 4:11:56 PM
class Solution {
public:
    bool wordPattern(string pattern, string s) {
        unordered_map<char,string>p2s;
        unordered_map<string,char>s2p;
        stringstream ss(s);
        vector<string>words;
        string temp;
        while(ss>>temp) words.push_back(temp);
        if(pattern.size()!=words.size()) return false;
        int n=pattern.size();
        for(int i=0;i<n;i++){
            char letter=pattern[i];
            string word=words[i];
            if((p2s.count(letter) && p2s[letter]!=word) || (s2p.count(word) && s2p[word]!=letter)) return false;
            p2s[letter]=word;
            s2p[word]=letter;
        }
        return true;
    }
};