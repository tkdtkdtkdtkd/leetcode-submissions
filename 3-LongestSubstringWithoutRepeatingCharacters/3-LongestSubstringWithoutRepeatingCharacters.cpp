// Last updated: 12/25/2026, 4:19:44 PM
class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int n=s.size();
        int length=0;
        vector<int>lastseen(128,-1);
        int left=0;
        for(int right=0;right<n;right++){
            char curr=s[right];
            if(lastseen[curr]>=left){
                left=lastseen[curr]+1;
            }
            lastseen[curr]=right;
            length=max(length,right-left+1);
        }
        return length;
    }
};