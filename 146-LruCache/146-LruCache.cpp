// Last updated: 12/25/2026, 4:14:50 PM
class LRUCache {

class node{

public:
    int key; int value;
    node* next; node* prev;

    node(int _key,int _value){
        key=_key;
        value=_value;
        next=nullptr;
        prev=nullptr;
    }
};

public:

    int cap;

    unordered_map<int,node*>cacheMap;

    node* head=new node(-1,-1);
    node* tail=new node(-1,-1);

    LRUCache(int capacity) {
        cap=capacity;
        head->next=tail;
        tail->prev=head;
    }

    void deleteNode(node* toDelete){
        node* prevNode=toDelete->prev;
        node* nextNode=toDelete->next;
        prevNode->next=nextNode;
        nextNode->prev=prevNode;
    }

    void insertAfterHead(node *toAdd){
        node* nextNode=head->next;
        head->next=toAdd;
        toAdd->prev=head;
        toAdd->next=nextNode;
        nextNode->prev=toAdd;
    }
    
    int get(int key) {
        if(cacheMap.find(key)!=cacheMap.end()){
            node* reqNode=cacheMap[key];
            cacheMap.erase(key);
            deleteNode(reqNode);
            insertAfterHead(reqNode);
            cacheMap[key]=head->next;
            return head->next->value;
        }
        return -1;
    }
    
    void put(int key, int value) {
        if(cacheMap.find(key)!=cacheMap.end()){
            node* foundNode=cacheMap[key];
            cacheMap.erase(key);
            deleteNode(foundNode);
        }
        else if(cacheMap.size()==cap){
            cacheMap.erase(tail->prev->key);
            deleteNode(tail->prev);
        }
        insertAfterHead(new node(key,value));
        cacheMap[key]=head->next;
    }
};

/**
 * Your LRUCache object will be instantiated and called as such:
 * LRUCache* obj = new LRUCache(capacity);
 * int param_1 = obj->get(key);
 * obj->put(key,value);
 */