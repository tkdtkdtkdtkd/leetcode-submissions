// Last updated: 12/25/2026, 4:16:49 PM
class Solution {
public:
    string minWindow(string s, string t) {
        int ns = s.size(), nt = t.size();
        if (nt > ns)
            return "";
        unordered_map<char, int> charFreq;
        for (auto c : t)
            charFreq[c]++;
        int reqCount = charFreq.size();
        int matched = 0;
        unordered_map<char, int> windowFreq;
        int i = 0, length = INT_MAX, start = 0;
        for (int j = 0; j < ns; j++) {
            windowFreq[s[j]]++;
            if (charFreq[s[j]] == windowFreq[s[j]]) {
                matched++;
            }
            while (matched == reqCount) {
                if (j - i + 1 < length) {
                    length = j - i + 1;
                    start = i;
                }
                windowFreq[s[i]]--;
                if (charFreq.count(s[i]) && windowFreq[s[i]] < charFreq[s[i]])
                    matched--;
                i++;
            }
        }
        return length == INT_MAX ? "" : s.substr(start, length);
    }
};