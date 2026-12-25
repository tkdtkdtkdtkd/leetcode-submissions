// Last updated: 12/25/2026, 4:07:52 PM
class Solution {
public:
    int maximum69Number(int num) {
        string no = to_string(num);
        int n = no.size();
        for (int i = 0; i < n; i++) {
            if (no[i] == '6') {
                no[i] = '9';
                break;
            }
        }
        num = stoi(no);
        return num;
    }
};