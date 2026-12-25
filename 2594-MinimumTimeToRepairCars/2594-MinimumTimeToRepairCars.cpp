// Last updated: 12/25/2026, 4:05:28 PM
class Solution {
public:
    using ll = long long;

    bool check(ll cap, vector<int>& ranks, int cars) {
        for (int i = 0; i < ranks.size(); i++) {
            int n = 1;
            while (1LL * ranks[i] * n * n <= cap) {
                n++;
            }
            cars -= (n - 1);
            if (cars <= 0)
                return true;
        }
        return false;
    }

    long long repairCars(vector<int>& ranks, int cars) {
        ll low = *min_element(ranks.begin(), ranks.end());
        ll high =
            1LL * (*max_element(ranks.begin(), ranks.end())) * cars * cars;
        ll ans = high;

        while (low <= high) {
            ll mid = (low + high) / 2;
            if (check(mid, ranks, cars)) {
                ans = mid;
                high = mid - 1;
            } else
                low = mid + 1;
        }
        return ans;
    }
};