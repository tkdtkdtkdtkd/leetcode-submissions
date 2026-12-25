// Last updated: 12/25/2026, 4:09:14 PM
class Solution {
public:
    int bagOfTokensScore(vector<int>& tokens, int power) {
        sort(tokens.begin(),tokens.end());
        int n=tokens.size();
        int left=0,right=n-1;
        int score=0,maxi=0;

        while(left<=right){
            // Strategy 1: Play tokens face-up (gain score)
            // Check left <= right FIRST before accessing tokens[left]
            while(left <= right && power >= tokens[left]){
                power-=tokens[left];
                score++;
                left++;
                maxi=max(maxi,score);
            }

            // Strategy 2: Play tokens face-down (gain power)
            // This is executed if we can't play face-up but have a score to sacrifice
            // This condition is also critical to ensure left < right before accessing tokens[right]
            // And also that we actually *can* play face-down (score >= 1)
            if (left <= right && score >= 1 && power < tokens[left]) {
                power+=tokens[right];
                score--;
                right--;
            } else {
                // If we can't play face-up AND can't play face-down, then we are done.
                break;
            }
        }
        return maxi;
    }
};