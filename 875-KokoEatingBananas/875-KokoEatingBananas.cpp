// Last updated: 12/25/2026, 4:09:36 PM
class Solution {
public:

    using ll=long long;

    int hours_req(vector<int>& piles,ll k){
        ll hours=0;
        for(auto num:piles) hours+=(num+k-1)/k;
        return hours;
    }

    int minEatingSpeed(vector<int>& piles, int h) {
        ll total_bananas=accumulate(piles.begin(),piles.end(),0LL);
        ll low=(total_bananas+h-1)/h;
        ll high=*max_element(piles.begin(),piles.end());
        
        ll ans=high;
        while(low<=high){
            ll mid=(low+high)/2;
            ll hours=hours_req(piles,mid);
            if(hours<=h){
                ans=mid;
                high=mid-1;
            }
            else low=mid+1;
        }
        return static_cast<int>(ans);
    }
};