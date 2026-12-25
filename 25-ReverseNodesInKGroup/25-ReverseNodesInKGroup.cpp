// Last updated: 12/25/2026, 4:18:54 PM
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

    ListNode* get_kth_node(ListNode*temp,int k){
        k--;
        while(temp!=NULL&&k--){
            temp=temp->next;
        }
        return temp;
    }

    void reverse_this_part(ListNode *temp){
        ListNode *prev=NULL;
        while(temp!=NULL){
            ListNode *front=temp->next;
            temp->next=prev;
            prev=temp;
            temp=front;
        }
    }

    ListNode* reverseKGroup(ListNode* head, int k) {
        ListNode *temp=head,*prev=NULL;
        while(temp!=NULL){
            ListNode *kth_node=get_kth_node(temp,k);
            if(kth_node==NULL){
                if(prev) prev->next=temp; break;
            }
            ListNode *nextNode=kth_node->next;
            kth_node->next=NULL;
            reverse_this_part(temp);
            if(temp==head) head=kth_node;
            else prev->next=kth_node;
            prev=temp;
            temp=nextNode;
        }
        return head;
    }
};