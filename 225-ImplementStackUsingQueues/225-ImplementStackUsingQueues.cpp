// Last updated: 12/25/2026, 4:12:45 PM
class MyStack {

private:
    int arr[1000];
    int topp;

public:
    MyStack() {
        topp=-1;
    }
    
    void push(int x) {
        arr[++topp]=x;
    }
    
    int pop() {
        if(topp==-1) return -1;
        topp--;
        return arr[topp+1];
    }
    
    int top() {
        if(topp==-1) return -1;
        return arr[topp];
    }
    
    bool empty() {
        if(topp==-1) return true;
        return false;
    }
};

/**
 * Your MyStack object will be instantiated and called as such:
 * MyStack* obj = new MyStack();
 * obj->push(x);
 * int param_2 = obj->pop();
 * int param_3 = obj->top();
 * bool param_4 = obj->empty();
 */