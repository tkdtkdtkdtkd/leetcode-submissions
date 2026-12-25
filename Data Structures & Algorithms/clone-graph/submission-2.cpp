/*
// Definition for a Node.
class Node {
public:
    int val;
    vector<Node*> neighbors;
    Node() {
        val = 0;
        neighbors = vector<Node*>();
    }
    Node(int _val) {
        val = _val;
        neighbors = vector<Node*>();
    }
    Node(int _val, vector<Node*> _neighbors) {
        val = _val;
        neighbors = _neighbors;
    }
};
*/

class Solution {
public:
    Node* cloneGraph(Node* node) {
        unordered_map<Node*,Node*>mpp;
        if(!node) return NULL;
        queue<Node*>q;
        q.push(node);
        Node* copy=new Node(node->val);
        mpp[node]=copy;
        while(!q.empty()){
            Node* node=q.front();
            q.pop();
            for(Node* neighbor:node->neighbors){
                if(!mpp.count(neighbor)){
                    mpp[neighbor]=new Node(neighbor->val);
                    q.push(neighbor);
                } 
                mpp[node]->neighbors.push_back(mpp[neighbor]);
            }
        }
        return copy;
    }
};
