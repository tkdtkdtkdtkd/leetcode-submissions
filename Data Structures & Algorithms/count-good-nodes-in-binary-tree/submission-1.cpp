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
    int goodNodes(TreeNode* root) {
        if(!root) return 0;
        return helper(root,root->val);
    }

    int helper(TreeNode* root,int path_max){
        if(!root) return 0;
        if(path_max>root->val) return helper(root->left,path_max)+helper(root->right,path_max);
        else return 1+helper(root->left,root->val)+helper(root->right,root->val);
    }
};
