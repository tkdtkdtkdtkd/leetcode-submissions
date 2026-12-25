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

    void dfs(TreeNode* root,int &cnt,int k,int &res){
        if(!root) return;
        dfs(root->left,cnt,k,res);
        cnt++;
        if(cnt==k){
            res=root->val;
            return;
        } 
        dfs(root->right,cnt,k,res);
    }

    int kthSmallest(TreeNode* root, int k) {
        int res=-1;
        int cnt=0;  
        dfs(root,cnt,k,res);
        return res;
    }
};
