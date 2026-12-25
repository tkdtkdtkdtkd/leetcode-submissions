// Last updated: 12/25/2026, 4:10:01 PM
using ll=long long;

class Solution {
public:

    bool rabinKarp(string &text, string &pattern) {
        int n = text.size(), m = pattern.size();

        const ll MOD = 1000000007; // large prime
        const ll P = 31;           // base

        // Precompute powers
        vector<ll> power(n+1, 1);
        for (int i=1; i<=n; i++)
            power[i] = (power[i-1] * P) % MOD;

        // Build prefix hash for text
        vector<ll> prefix(n+1, 0);
        for (int i=0; i<n; i++) {
            prefix[i+1] = (prefix[i] * P + (text[i]-'a'+1)) % MOD;
        }

        // Compute hash of pattern
        ll patHash = 0;
        for (int i=0; i<m; i++) {
            patHash = (patHash * P + (pattern[i]-'a'+1)) % MOD;
        }

        // Lambda for substring hash [l..r]
        auto getHash = [&](int l, int r) {
            int len = r - l + 1;
            ll h = (prefix[r+1] - (prefix[l] * power[len]) % MOD + MOD) % MOD;
            return h;
        };

        // Sliding window check
        for (int i=0; i+m-1<n; i++) {
            if (getHash(i, i+m-1) == patHash) {
                return true;
            }
        }
        return false;
    }

    int repeatedStringMatch(string a, string b) {
        int na=a.size(),nb=b.size();
        int cnt=1;
        string s=a;
        int n=na;
        while(na<nb){
            a+=s;
            na+=n;
            cnt++;
        }
        if(rabinKarp(a,b)) return cnt;
        a+=s; cnt++;
        if(rabinKarp(a,b)) return cnt;
        return -1;
    }
};