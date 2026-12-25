// Last updated: 12/25/2026, 4:15:26 PM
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

private:
    map<Node*,Node*>vis;

    Node* dfs(Node* node){
        if(node==NULL) return NULL;
        if(vis.count(node)) return vis[node];
        Node* clonedNode=new Node(node->val);
        vis[node]=clonedNode;
        for(auto it:node->neighbors){
            vis[node]->neighbors.push_back(dfs(it));
        }
        return clonedNode;
    }

public:
    Node* cloneGraph(Node* node) {
        return dfs(node);
    }
};