// Last updated: 12/25/2026, 4:17:29 PM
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
    ListNode* rotateRight(ListNode* head, int k) {
        if(head==NULL||head->next==NULL) return head;
        ListNode* temp=head;
        int len=0;
        while(temp!=NULL&&temp->next!=NULL){
            len++; temp=temp->next;
        }
        k%=(len+1);
        temp->next=head;
        int to_move=len-k;
        ListNode* temp2=head;
        while(to_move--) temp2=temp2->next;
        head=temp2->next;
        temp2->next=NULL;
        return head;
    }
};