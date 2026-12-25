// Last updated: 12/25/2026, 4:11:14 PM
class Solution {
public:
    vector<int> findAnagrams(string s, string p) {
        int size_s=s.size(),size_p=p.size();
        if(size_p>size_s) return {};
        vector<int>ans;
        int left=0;
        map<char,int>window_in_s,freqmap_p;
        int right=left+size_p-1;
        for(int i=left;i<=right;i++){
            window_in_s[s[i]]++;
        }
        for(auto ch:p) freqmap_p[ch]++;
        if(freqmap_p==window_in_s) ans.push_back(left);
        for(int i=1;i<=size_s-size_p;i++){
            
            window_in_s[s[i-1]]--;
            if(window_in_s[s[i-1]]==0) window_in_s.erase(s[i-1]);
            window_in_s[s[i+size_p-1]]++;
            if(freqmap_p==window_in_s) ans.push_back(i);
        }
        return ans;
    }
};