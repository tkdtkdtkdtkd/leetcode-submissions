// Last updated: 12/25/2026, 4:18:59 PM
class Solution {
public:
    bool isValid(string s) {
        stack<char>brackets;
        for(char it:s){
            if(it=='(' || it=='{' || it=='[') brackets.push(it);
            else{
                if(brackets.empty()) return false;
                else{
                    char topChar=brackets.top();
                    if(topChar=='(' && it!=')' || topChar=='{' && it!='}' || topChar=='[' && it!=']') return false;
                    
                    brackets.pop();
                }
            }
        }
        return (brackets.empty());
    }
};