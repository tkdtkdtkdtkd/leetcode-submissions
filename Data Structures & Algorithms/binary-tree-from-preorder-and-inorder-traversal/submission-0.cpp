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
    TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
        if(preorder.empty() || inorder.empty()) return NULL;
        TreeNode* root=new TreeNode(preorder[0]);
        int i=0;
        while(inorder[i]!=preorder[0]) i++;
        vector<int>preorder_left(preorder.begin()+1,preorder.begin()+i+1);
        vector<int>preorder_right(preorder.begin()+i+1,preorder.end());
        vector<int>inorder_left(inorder.begin(),inorder.begin()+i);
        vector<int>inorder_right(inorder.begin()+i+1,inorder.end());
        root->left=buildTree(preorder_left,inorder_left);
        root->right=buildTree(preorder_right,inorder_right);
        return root;
    }
};
