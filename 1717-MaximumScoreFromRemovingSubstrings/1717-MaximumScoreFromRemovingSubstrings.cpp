// Last updated: 12/25/2026, 4:06:52 PM
class Solution {
public:
    int maximumGain(string s, int x, int y) {
        string first = "ab", second = "ba";
        if (y > x) {
            swap(x, y);
            swap(first, second);
        }

        int res = 0;
        stack<char>st;

        for(char ch:s){
            if(!st.empty() && st.top()==first[0] && ch==first[1]){
                res+=x;
                st.pop();
            }
            else st.push(ch);
        }

        string remaining;

        while(!st.empty()){
            remaining+=st.top();
            st.pop();
        }
        reverse(remaining.begin(),remaining.end());

        for(char ch:remaining){
            if(!st.empty() && st.top()==second[0] && ch==second[1]){
                res+=y;
                st.pop();
            }
            else st.push(ch);
        }

        return res;
    }
};
