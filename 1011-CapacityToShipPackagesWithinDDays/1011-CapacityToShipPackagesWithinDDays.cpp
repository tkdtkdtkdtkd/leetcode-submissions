// Last updated: 12/25/2026, 4:08:54 PM
class Solution {
public:

    using ll=long long;

    bool canSplit(ll X,vector<int>& weights, int days){
        ll currsum=0;
        int noOfSubarrays=1;
        for(int num:weights){
            if(num>X) return false;
            if(currsum+num<=X) currsum+=num;
            else{
                currsum=num;
                noOfSubarrays++;
                if(noOfSubarrays>days) return false;
            }
        }
        return true;
    }

    int shipWithinDays(vector<int>& weights, int days) {
        ll low=*max_element(weights.begin(),weights.end());
        ll high=accumulate(weights.begin(),weights.end(),0LL);
        ll ans=high;
        while(low<=high){
            ll mid=(low+high)/2;
            if(canSplit(mid,weights,days)){
                ans=mid;
                high=mid-1;
            }
            else low=mid+1;
        }
        return static_cast<int>(ans);
    }
};