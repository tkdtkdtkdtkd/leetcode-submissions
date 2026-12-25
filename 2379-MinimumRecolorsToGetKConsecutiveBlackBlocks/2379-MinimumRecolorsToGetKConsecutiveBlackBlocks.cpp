// Last updated: 12/25/2026, 4:05:57 PM
class Solution {
public:
    int minimumRecolors(string blocks, int k) {
        map<char,int>freq;
        for(int i=0;i<k;i++) freq[blocks[i]]++;
        int n=blocks.size();
        int ans=freq['W'];
        for(int i=1;i<=n-k;i++){
            freq[blocks[i-1]]--;
            freq[blocks[i+k-1]]++;
            ans=min(ans,freq['W']);
        }
        return ans;
    }
};