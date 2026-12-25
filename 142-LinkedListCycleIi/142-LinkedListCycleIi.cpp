// Last updated: 12/25/2026, 4:14:56 PM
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
    ListNode *detectCycle(ListNode *head) {
        ListNode *temp=head;
        unordered_map<ListNode*,int>mpp;
        while(temp!=NULL){
            if(mpp.find(temp)!=mpp.end()) return temp;
            mpp[temp]=1;
            temp=temp->next;
        }
        return NULL;
    }
};