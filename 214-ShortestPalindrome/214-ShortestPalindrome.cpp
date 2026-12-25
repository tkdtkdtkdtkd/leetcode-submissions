// Last updated: 12/25/2026, 4:12:59 PM
class Solution {
public:
    vector<int> makeZ(string s) {
        int n = s.size();
        vector<int> z(n, 0);
        int l = 0, r = 0;
        for (int i = 1; i < n; i++) {
            if (i <= r) {
                z[i] = min(z[i - l], r - i + 1);
            }
            while (i + z[i] < n && s[i + z[i]] == s[z[i]])
                z[i]++;
            if (i + z[i] > r) {
                r = i + z[i];
                l = i;
            }
        }
        return z;
    }

    string shortestPalindrome(string s) {
        int n = s.size();
        string rev = s;
        reverse(rev.begin(), rev.end());
        string master = s + "$" + rev;
        vector<int> z = makeZ(master);
        int longest = 0;
        for (int i = n + 1; i < 2 * n + 1; i++) {
            if (i + z[i] == 2 * n + 1) {
                longest = z[i];
                break;
            }
        }
        string to_add = s.substr(longest);
        reverse(to_add.begin(), to_add.end());
        return to_add + s;
    }
};