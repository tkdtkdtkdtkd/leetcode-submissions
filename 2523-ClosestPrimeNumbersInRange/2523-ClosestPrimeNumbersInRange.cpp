// Last updated: 12/25/2026, 4:05:37 PM
class Solution {
public:

    void sieve(int left,int right,vector<int>&temp){
        vector<bool>isPrime(right+1,true);
        isPrime[0]=isPrime[1]=false;
        for(int p=2;p*p<=right;p++){
            if(isPrime[p]){
                for(int i=p*p;i<=right;i+=p) isPrime[i]=false;
            }
        }
        for(int i=left;i<=right;i++){
            if(isPrime[i]) temp.push_back(i);
        }
    }

    vector<int> closestPrimes(int left, int right) {
        int first = -1, second =- 1;
        vector<int> temp;
        sieve(left,right,temp);
        int gap = 1e9;
        for (int i = 1; i < temp.size(); i++) {
            if (temp[i] - temp[i - 1] < gap) {
                gap = temp[i] - temp[i - 1];
                first = temp[i - 1];
                second = temp[i];
            }
        }
        return {first,second};
    }
};