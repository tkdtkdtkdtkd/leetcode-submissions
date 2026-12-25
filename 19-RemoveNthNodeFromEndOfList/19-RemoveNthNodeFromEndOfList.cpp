// Last updated: 12/25/2026, 4:19:02 PM
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        ListNode *slow = head, *fast = head;
        int n_temp=n;
        while(n_temp--&&fast!=NULL){
            fast=fast->next;
        }
        if(fast==NULL){
            return head->next;
        }
        while(fast->next!=NULL){
            slow=slow->next; fast=fast->next;
        }
        ListNode* tbd=slow->next;
        slow->next=slow->next->next;
        delete (tbd);
        return head;
    }
};