// Last updated: 12/25/2026, 4:10:07 PM
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 * int val;
 * TreeNode *left;
 * TreeNode *right;
 * TreeNode() : val(0), left(nullptr), right(nullptr) {}
 * TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 * TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    int widthOfBinaryTree(TreeNode* root) {
        if(root==NULL) return 0;
        // Change the second element of the pair in the queue to long long
        queue<pair<TreeNode*, long long>> q; 
        q.push({root, 0LL}); // Use 0LL to ensure it's a long long literal
        int ans = 1;

        while(!q.empty()){
            // Change minn to long long
            long long minn = q.front().second; 
            // Change first and last to long long
            long long first, last; 
            int n = q.size();

            for(int i = 0; i < n; i++){
                auto it = q.front();
                TreeNode* node = it.first;
                // Change num to long long
                long long num = it.second - minn; 
                q.pop();

                if(i == 0) first = num;
                if(i == n - 1) last = num;

                // Ensure multiplications are done with long long
                if(node->left) q.push({node->left, num * 2}); 
                if(node->right) q.push({node->right, num * 2 + 1});
            }
            ans = max(ans, (int)(last - first + 1)); // Cast back to int if width won't exceed int max
        }
        return ans;
    }
};