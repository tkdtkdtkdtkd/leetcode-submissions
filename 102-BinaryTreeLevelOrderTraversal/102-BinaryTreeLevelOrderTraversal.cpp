// Last updated: 12/25/2026, 4:16:14 PM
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
    vector<vector<int>> levelOrder(TreeNode* root) {
        vector<vector<int>>ans;
        if(root==NULL) return ans;
        queue<pair<TreeNode*,int>>q;
        q.push({root,0});
        while(!q.empty()){
          int n=q.size();
          vector<int>temp;
          for(int i=0;i<n;i++){
            TreeNode* node=q.front().first;
            int level=q.front().second;
            temp.push_back(node->val);
            q.pop();
            if(node->left) q.push({node->left,level+1});
            if(node->right) q.push({node->right,level+1});
          }
          ans.push_back(temp);
        }
        return ans;
    }
};