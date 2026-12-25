// Last updated: 12/25/2026, 4:12:27 PM
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode(int x) : val(x), next(NULL) {}
 * };
 */
class Solution {
public:
    void deleteNode(ListNode* node) {
        node->val=node->next->val;
        ListNode *tbd=node->next;
        if(node->next->next!=NULL){
            node->next=node->next->next;
            delete (tbd);
        } 
        else{
            node->next=NULL;
            delete (tbd);
        }
        return;
    }
};