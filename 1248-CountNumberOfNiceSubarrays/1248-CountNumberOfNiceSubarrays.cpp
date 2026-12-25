// Last updated: 12/25/2026, 4:08:07 PM
class Solution {
public:

    Solution() {
        std::ios::sync_with_stdio(false);
        std::cin.tie(NULL);
    }

    int numberOfSubarrays(vector<int>& nums, int k) {
        std::ios::sync_with_stdio(false);
        std::cin.tie(NULL);
        vector<int>odd_idx;
        odd_idx.push_back(-1);
        int n=nums.size(),cnt=0;
        for(int i=0;i<n;i++) if(nums[i]%2) odd_idx.push_back(i);
        odd_idx.push_back(n);
        if(odd_idx.size()-2<k) return 0;
        for(int i=1;i<odd_idx.size()-k;i++){
            cnt+=(odd_idx[i]-odd_idx[i-1])*(odd_idx[i+k]-odd_idx[i+k-1]);
        }
        return cnt;
    }
};