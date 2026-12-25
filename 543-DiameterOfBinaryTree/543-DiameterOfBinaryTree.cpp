// Last updated: 12/25/2026, 4:10:44 PM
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

    int maxDia=0;

    int maxlength(TreeNode* root){
        if(root==NULL) return 0;
        int left=maxlength(root->left);
        int right=maxlength(root->right);
        maxDia=max(maxDia,left+right);
        return 1+max(left,right);
    }

    int diameterOfBinaryTree(TreeNode* root) {
        maxlength(root);
        return maxDia;
    }
};