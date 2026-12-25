// Last updated: 12/25/2026, 4:09:03 PM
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
    vector<vector<int>> verticalTraversal(TreeNode* root) {
        map<int,map<int,multiset<int>>>mpp;
        queue<pair<TreeNode*,pair<int,int>>>q;
        q.push({root,{0,0}});
        while(!q.empty()){
            auto it=q.front();
            TreeNode* node=it.first;
            int line=it.second.first;
            int level=it.second.second;
            mpp[line][level].insert(node->val);
            if(node->left!=NULL) q.push({node->left,{line-1,level+1}});
            if(node->right!=NULL) q.push({node->right,{line+1,level+1}});
            q.pop();
        }
        vector<vector<int>>ans;
        for(auto it1:mpp){
            vector<int>v;
            for(auto it2:it1.second){
                for(auto it3:it2.second) v.push_back(it3);
            }
            ans.push_back(v);
        }
        return ans;
    }
};