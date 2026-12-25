// Last updated: 12/25/2026, 4:15:02 PM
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

    void solver(TreeNode* root,vector<int>&ans){
        if(root==NULL) return;
        solver(root->left,ans); solver(root->right,ans);
        ans.push_back(root->val);
        
    }

    vector<int> postorderTraversal(TreeNode* root) {
        vector<int>ans;
        solver(root,ans);
        return ans;
    }
};