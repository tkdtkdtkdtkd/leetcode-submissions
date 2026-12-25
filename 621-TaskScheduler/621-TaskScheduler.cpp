// Last updated: 12/25/2026, 4:10:14 PM
class Solution {
public:
    int leastInterval(vector<char>& tasks, int n) {
        map<int,int>freq_map;
        for(auto ch:tasks) freq_map[ch]++;
        int max_freq=0,max_freq_cnt=1;
        for(auto &[ch,freq]:freq_map){
            if(freq==max_freq) max_freq_cnt++;
            else if(freq>max_freq){
                max_freq=freq;
                max_freq_cnt=1;
            }
        }
        return max((n+1)*(max_freq-1)+(max_freq_cnt),(int)tasks.size());
    }
};