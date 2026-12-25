// Definition for a Pair
// class Pair {
// public:
//     int key;
//     string value;
//
//     Pair(int key, string value) : key(key), value(value) {}
// };
class Solution {
   public:
    vector<vector<Pair>> insertionSort(vector<Pair>& pairs) {
        int n = pairs.size();
        vector<vector<Pair>>res;
        if(n==0) return res;
        res.push_back(pairs);
        for (int i = 1; i < n; i++) {
            int j = i;
            while (j - 1 >= 0 && pairs[j].key < pairs[j - 1].key) {
                swap(pairs[j], pairs[j - 1]);
                j--;
            }
            res.push_back(pairs);
        }
        return res;
    }
};
