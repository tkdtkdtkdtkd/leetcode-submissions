// Last updated: 12/25/2026, 4:15:12 PM
class Solution {
public:
    Node* copyRandomList(Node* head) {
        if (!head) return nullptr;

        // Step 1: Interleave copied nodes and set their random pointers in one pass.
        Node *curr = head;
        while (curr) {
            Node *copy = new Node(curr->val);
            copy->next = curr->next;
            curr->next = copy;
            curr = copy->next;
        }

        // Step 2: Set random pointers for the copied nodes.
        curr = head;
        while (curr) {
            if (curr->random) {
                curr->next->random = curr->random->next;
            }
            curr = curr->next->next;
        }

        // Step 3: Separate the original and copied lists.
        curr = head;
        Node *newHead = head->next;
        Node *copyCurr = newHead;
        while (curr) {
            curr->next = curr->next->next;
            curr = curr->next;
            if (copyCurr->next) {
                copyCurr->next = copyCurr->next->next;
                copyCurr = copyCurr->next;
            }
        }

        return newHead;
    }
};