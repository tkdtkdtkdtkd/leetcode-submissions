class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        unordered_map<string,vector<string>>mpp;
        for(const auto &str:strs){
            string key(26,'0');
            for(char c:str){
                key[c-'a']++;
            }
            mpp[key].push_back(str);
        }
        vector<vector<string>>res;
        for(const auto &pair:mpp){
            res.push_back(pair.second);
        }
        return res;
    }
};
