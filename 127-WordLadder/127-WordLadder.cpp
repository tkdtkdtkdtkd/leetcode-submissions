// Last updated: 12/25/2026, 4:15:42 PM
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int ladderLength(string beginWord, string endWord, vector<string>& wordList) {
        unordered_set<string> dict(wordList.begin(), wordList.end());
        if (!dict.count(endWord)) return 0;

        queue<pair<string, int>> q;
        q.push({beginWord, 1});

        while (!q.empty()) {
            auto [word, steps] = q.front();
            q.pop();

            for (int i = 0; i < word.size(); i++) {
                string temp = word;
                for (char ch = 'a'; ch <= 'z'; ch++) {
                    if (temp[i] == ch) continue; // Skip if same char
                    temp[i] = ch;

                    if (temp == endWord) return steps + 1;

                    if (dict.count(temp)) {
                        dict.erase(temp);
                        q.push({temp, steps + 1});
                    }
                }
            }
        }
        return 0;
    }
};
