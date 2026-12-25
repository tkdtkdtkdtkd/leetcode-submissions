// Last updated: 12/25/2026, 4:06:32 PM
class FindSumPairs {
public:

    vector<int>nums1,nums2;
    unordered_map<int,int>freq2;

    FindSumPairs(vector<int>& nums1, vector<int>& nums2) {
        this->nums1=nums1;
        this->nums2=nums2;
        for(auto it:nums2) freq2[it]++;
    }
    
    void add(int index, int val) {
        if(index<0 || index>nums2.size()-1) return;
        int old=nums2[index];
        freq2[old]--;
        freq2[val+old]++;
        nums2[index]+=val;
    }
    
    int count(int tot) {
        int cnt=0;
        for(auto it:nums1){
            if(freq2.find(tot-it)!=freq2.end()) cnt+=freq2[tot-it];
        }
        return cnt;
    }
};

/**
 * Your FindSumPairs object will be instantiated and called as such:
 * FindSumPairs* obj = new FindSumPairs(nums1, nums2);
 * obj->add(index,val);
 * int param_2 = obj->count(tot);
 */