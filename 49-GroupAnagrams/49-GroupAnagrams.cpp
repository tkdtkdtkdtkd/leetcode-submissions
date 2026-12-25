// Last updated: 12/25/2026, 4:17:56 PM
class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        unordered_map<string,vector<string>>map;
        for(auto &str:strs){
            string s=str;
            sort(s.begin(),s.end());
            map[s].push_back(str);
        }
        vector<vector<string>>result;
        for(auto it:map){
            result.push_back(it.second);
        }
        return result;
    }
};