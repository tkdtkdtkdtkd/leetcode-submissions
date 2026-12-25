// Last updated: 12/25/2026, 4:11:15 PM
class Solution {
public:
    int characterReplacement(string s, int k) {
        ios_base::sync_with_stdio(false); cin.tie(nullptr);
        int left=0;
        int n=s.size();
        map<char,int>mpp;
        int maxfreq=1,maxlen=1;
        for(int right=0;right<n;right++){
            mpp[s[right]]++;
            maxfreq=max(maxfreq,mpp[s[right]]);
            while(right-left+1-maxfreq>k){
                mpp[s[left]]--;
                left++;
            }
            maxlen=max(maxlen,right-left+1);
        }
        return maxlen;
    }
};