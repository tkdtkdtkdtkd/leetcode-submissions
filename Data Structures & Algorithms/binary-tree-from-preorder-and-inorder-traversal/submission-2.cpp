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

    int pre_idx=0;
    unordered_map<int,int>indices;

    TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
        int l=0,r=inorder.size()-1;
        for(int i=l;i<=r;i++){
            indices[inorder[i]]=i;
        }
        return dfs(preorder,l,r);
    }

    TreeNode* dfs(vector<int>& preorder, int l,int r){
        if(l>r) return NULL;
        int root_val=preorder[pre_idx++];
        TreeNode* root=new TreeNode(root_val);
        int i=indices[root_val];
        root->left=dfs(preorder,l,i-1);
        root->right=dfs(preorder,i+1,r);
        return root;
    }
};
