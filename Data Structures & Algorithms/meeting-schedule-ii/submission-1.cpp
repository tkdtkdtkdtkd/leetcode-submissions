/**
 * Definition of Interval:
 * class Interval {
 * public:
 *     int start, end;
 *     Interval(int start, int end) {
 *         this->start = start;
 *         this->end = end;
 *     }
 * }
 */

class Solution {
public:
    int minMeetingRooms(vector<Interval>& intervals) {
        if(intervals.empty()) return 0;
        vector<int>start_times,end_times;
        for(auto interval:intervals){
            start_times.push_back(interval.start);
            end_times.push_back(interval.end);
        }
        sort(start_times.begin(),start_times.end());
        sort(end_times.begin(),end_times.end());
        int i=1,j=0,n=intervals.size(),days=1,meetings=1;
        while(i<n && j<n){
            if(start_times[i]<end_times[j]){
                meetings++;
                i++;
            }
            else{
                meetings--;
                j++;
            }
            days=max(days,meetings);
        }
        return days;
    }
};
