// Last updated: 12/25/2026, 4:12:40 PM
class MyQueue {

private:
    stack<int>s1;
    stack<int>s2;

    void transfer(stack<int>&from,stack<int>&to){
        while(!from.empty()){
            to.push(from.top());
            from.pop();
        }
    }

public:
    MyQueue() {
    }
    
    void push(int x) {
        transfer(s1,s2);
        s1.push(x);
        transfer(s2,s1);
    }
    
    int pop() {
        int value= s1.top();
        s1.pop();
        return value;
    }
    
    int peek() {
        return s1.top();
    }
    
    bool empty() {
        return s1.empty();
    }
};

/**
 * Your MyQueue object will be instantiated and called as such:
 * MyQueue* obj = new MyQueue();
 * obj->push(x);
 * int param_2 = obj->pop();
 * int param_3 = obj->peek();
 * bool param_4 = obj->empty();
 */