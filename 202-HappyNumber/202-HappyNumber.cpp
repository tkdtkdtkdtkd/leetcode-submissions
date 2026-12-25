// Last updated: 12/25/2026, 4:13:38 PM
using ll=long long;

class Solution {
public:

    ll calculate(ll n){
        ll ans=0;
        while(n>0){
            ans+=(n%10)*(n%10);
            n/=10;
        }
        return ans;
    }

    bool isHappy(int n) {
        unordered_set<ll>st;
        ll squared=calculate((ll)n);
        st.insert(squared);
        while(squared!=1){
            squared=calculate(squared);
            if(st.find(squared)!=st.end()) return false;
            st.insert(squared);
        }
        return true;
    }
};