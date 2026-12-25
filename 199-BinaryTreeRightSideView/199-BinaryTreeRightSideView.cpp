// Last updated: 12/25/2026, 4:13:40 PM
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:

    void solver(TreeNode* node,vector<int>&ans,int level){
        if(node==NULL) return;
        if(level==ans.size()) ans.push_back(node->val);
        solver(node->right,ans,level+1);
        solver(node->left,ans,level+1);
    }

    vector<int> rightSideView(TreeNode* root) {
        vector<int>ans;
        solver(root,ans,0);
        return ans;
    }
};