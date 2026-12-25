// Last updated: 12/25/2026, 4:08:09 PM
class Solution {
public:

    struct Job{
        int start,end,profit;
    };

    static bool comparator(const Job&a,const Job&b){
        return (a.end<b.end);
    }

    int find(int i,vector<Job>&jobs,int target_time){
        int low=0,high=i-1,ans=-1;
        while(low<=high){
            int mid=(low+high)/2;
            if(jobs[mid].end<=target_time){
                ans=mid; low=mid+1;
            }
            else high=mid-1;
        }
        return ans;
    }

    int jobScheduling(vector<int>& startTime, vector<int>& endTime, vector<int>& profit) {
        
        int n=startTime.size();
        vector<Job>jobs(n);
        for(int i=0;i<n;i++){
            jobs[i]={startTime[i],endTime[i],profit[i]};
        }
        sort(jobs.begin(),jobs.end(),comparator);

        vector<int>dp(n,0);
        dp[0]=jobs[0].profit;

        for(int i=1;i<n;i++){
            int skip=dp[i-1];
            int not_skip=jobs[i].profit;
            int prev_job_idx=find(i,jobs,jobs[i].start);
            if(prev_job_idx!=-1) not_skip=jobs[i].profit+dp[prev_job_idx];
            dp[i]=max(skip,not_skip);
        }
        return dp[n-1];
    }
};