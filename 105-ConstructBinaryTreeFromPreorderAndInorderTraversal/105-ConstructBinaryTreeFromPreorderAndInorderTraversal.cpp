// Last updated: 12/25/2026, 4:16:10 PM
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left),
 * right(right) {}
 * };
 */
class Solution {
public:
    unordered_map<int, int> mpp;
    int pre_idx=0;

    TreeNode* solve(int in_start, int in_end,
                    vector<int>& preorder, vector<int>& inorder) {
        if (in_start > in_end || pre_idx >= preorder.size())
            return NULL;
        TreeNode* root = new TreeNode(preorder[pre_idx]);
        int i = mpp[preorder[pre_idx++]];
        root->left = solve(in_start, i - 1, preorder, inorder);
        root->right =
            solve(i + 1, in_end, preorder, inorder);
        return root;
    }

    TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
        int n = inorder.size();
        for (int i = 0; i < n; i++)
            mpp[inorder[i]] = i;
        return solve(0, n - 1, preorder, inorder);
    }
};