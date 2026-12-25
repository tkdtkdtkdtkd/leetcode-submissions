// Last updated: 12/25/2026, 4:04:48 PM
class Solution {
public:
    int possibleStringCount(string word) {
    int n=word.size();
    vector<char>temp;
    temp.push_back(word[0]);
    for(int i=1;i<n;i++){
        if(word[i]!=word[i-1]) temp.push_back(word[i]);
    }
    for(auto it:temp) cout<<it<<" ";
    cout<<endl;
    return word.size()-temp.size()+1;
}
};