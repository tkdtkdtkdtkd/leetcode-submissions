// Last updated: 12/25/2026, 4:12:36 PM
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

    ListNode *reverse_this_part(ListNode *temp){
        ListNode *prev=NULL;
        while(temp!=NULL){
            ListNode*front=temp->next;
            temp->next=prev;
            prev=temp;
            temp=front;
        }
        return prev;
    }

    bool isPalindrome(ListNode* head) {
        if(head==NULL&&head->next==NULL) return true;
        ListNode *slow=head,*fast=head;
        while(fast->next!=NULL&&fast->next->next!=NULL){
            slow=slow->next; fast=fast->next->next;
        }
        ListNode *head2=reverse_this_part(slow->next);
        while(head2!=NULL){
            if(head->val!=head2->val) return false;
            head=head->next; head2=head2->next;
        }
        return true;
    }
};