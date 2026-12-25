// Last updated: 12/25/2026, 4:18:42 PM
class Solution {
public:
    vector<int> findSubstring(string s, vector<string>& words) {
        vector<int> result;
        if (s.empty() || words.empty())
            return result;
        int wordLen = words[0].size();
        int totalWords = words.size();
        int sLen = s.size();
        int totalLen = wordLen * totalWords;
        if (sLen < totalLen)
            return result;
        unordered_map<string, int> wordCount;
        for (auto word : words)
            wordCount[word]++;
        for (int i = 0; i < wordLen; i++) {
            unordered_map<string, int> seen;
            int left = i;
            int count = 0;
            for (int j = i; j <= sLen - wordLen; j += wordLen) {
                string word = s.substr(j, wordLen);
                if (wordCount.count(word)) {
                    seen[word]++;
                    count++;
                    while (seen[word] > wordCount[word]) {
                        string leftWord = s.substr(left, wordLen);
                        seen[leftWord]--;
                        count--;
                        left += wordLen;
                    }
                    if (count == totalWords)
                        result.push_back(left);
                } else {
                    seen.clear();
                    count = 0;
                    left = j + wordLen;
                }
            }
        }
        return result;
    }
};