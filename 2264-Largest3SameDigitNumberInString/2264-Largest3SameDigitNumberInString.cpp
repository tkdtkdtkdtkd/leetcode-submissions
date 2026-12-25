// Last updated: 12/25/2026, 4:06:01 PM
class Solution {
public:
    string largestGoodInteger(string num) {
        int l = 0;
        int n = num.size();
        int maxi = INT_MIN;
        string res;
        while (l + 2 < n) {
            if (num[l] == num[l + 1] && num[l + 1] == num[l + 2]) {
                if (stoi(num.substr(l, 3)) > maxi) {
                    maxi = stoi(num.substr(l, 3));
                    res = num.substr(l, 3);
                }
            }
            l++;
        }
        return res;
    }
};