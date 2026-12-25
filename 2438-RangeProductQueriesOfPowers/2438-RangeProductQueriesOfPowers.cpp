// Last updated: 12/25/2026, 4:05:40 PM
class Solution {
public:
    const int MOD = 1e9 + 7;

    long long modpow(long base,long exp){
        long long res=1;
        while(exp){
            if(exp & 1) res=(res*base)%MOD;
            base=(base*base)%MOD;
            exp=exp>>1;
        }
        return res;
    }

    vector<int> productQueries(int n, vector<vector<int>>& queries) {
        vector<int> powers;
        for (int bit = 0; bit < 31; bit++) {
            if (n & (1 << bit))
                powers.push_back(bit);
        }
        int size = powers.size();
        vector<long long> prefix(size + 1, 0);
        for (int i = 0; i < size; i++) {
            prefix[i + 1] = prefix[i] + powers[i];
        }
        vector<int> ans;
        for (auto& q : queries) {
            int u = q[0], v = q[1];
            ans.push_back((int)modpow(2,prefix[v+1]-prefix[u]));
        }
        return ans;
    }
};