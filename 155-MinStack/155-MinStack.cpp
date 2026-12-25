// Last updated: 12/25/2026, 4:14:32 PM
using ll=long long;

class MinStack {
public:

    stack<ll>st;
    ll mini=INT_MAX;

    MinStack() {
        
    }
    
    void push(int val) {
        val=(ll)val;
        if(st.empty()){
            st.push(val); mini=val;
        }
        else{
            if(val<mini){
                st.push(2LL*val-mini);
                mini=val;
            }
            else st.push(val);
        }
    }
    
    void pop() {
        if(st.empty()) return;
        if(st.top()<mini) mini=2LL*mini-st.top();
        st.pop();
    }
    
    int top() {
        if(st.empty()) return -1;
        if(st.top()<mini) return mini;
        return st.top();
    }
    
    int getMin() {
        return mini;
    }
};

/**
 * Your MinStack object will be instantiated and called as such:
 * MinStack* obj = new MinStack();
 * obj->push(val);
 * obj->pop();
 * int param_3 = obj->top();
 * int param_4 = obj->getMin();
 */