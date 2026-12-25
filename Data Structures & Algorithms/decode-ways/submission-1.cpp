class Solution {
public:
    int numDecodings(string s) {
        int n=s.size();
        if(s[0]-'0'==0) return 0;
        if(n==1) return 1;
        int ways1=1,ways2=1;
        for(int i=1;i<n;i++){
            int temp=0;
            int double_digit=(s[i-1]-'0')*10+(s[i]-'0');
            if(10<=double_digit && double_digit<=26) temp+=ways1;
            if(s[i]-'0'!=0) temp+=ways2;
            ways1=ways2;
            ways2=temp;
        }
        return ways2;
    }
};
