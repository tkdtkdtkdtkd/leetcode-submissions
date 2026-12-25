// Last updated: 12/25/2026, 4:07:34 PM
class Solution {
public:
    using ll = long long;

    bool canMakeBouquets(ll mid, vector<int>& bloomDay, int m, int k) {
        int n = bloomDay.size();
        int i = 0, cnt = 0, noOfBouquets = 0;
        while (i < n) {
            if (cnt == 0 && bloomDay[i] - mid <= 0) {
                while (i < n && bloomDay[i] - mid <= 0 && cnt != k) {
                    cnt++;
                    i++;
                }
                if (cnt == k) {
                    noOfBouquets++;
                    if (noOfBouquets == m)
                        return true;
                }
                cnt = 0;
            } else
                i++;
        }
        return false;
    }

    int minDays(vector<int>& bloomDay, int m, int k) {
        ll n = bloomDay.size();
        ll flowers_req = 1LL * m * k;
        if (n < flowers_req)
            return -1;
        ll low = *min_element(bloomDay.begin(), bloomDay.end());
        ll high = *max_element(bloomDay.begin(), bloomDay.end());
        ll ans = high;
        while (low <= high) {
            ll mid = (low + high) / 2;
            if (canMakeBouquets(mid, bloomDay, m, k)) {
                ans = mid;
                high = mid - 1;
            } else
                low = mid + 1;
        }
        return (int)ans;
    }
};