class Solution {
public:

    bool isPalindrome(string s){
        int left=0,right=s.size()-1;
        while(left<=right){
            if(s[left]!=s[right]) return false;
            left++; right--;
        }
        return true;
    }

    string longestPalindrome(string s) {
        int n=s.size(),maxlen=0;
        string ans="";
        for(int i=0;i<n;i++){
            for(int j=i;j<n;j++){
                if(isPalindrome(s.substr(i,j-i+1))){
                    if(j-i+1>maxlen){
                        ans=s.substr(i,j-i+1);
                        maxlen=j-i+1;
                    }
                } 
            }
        }
        return ans;
    }
};
