// Last updated: 12/25/2026, 4:09:16 PM
class Solution {
public:
    int minAddToMakeValid(string s) {
        stack<char>st;
        for(auto ch:s){
            if(ch=='('){
                st.push(ch);
            }
            else{
                if(!st.empty() && st.top()=='(') st.pop();
                else st.push(ch);
            }
        }
        return st.size();
    }
};