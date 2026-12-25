// Last updated: 12/25/2026, 4:04:18 PM
class Solution {
public:
    int earliestFinishTime(vector<int>& landStartTime,
                           vector<int>& landDuration,
                           vector<int>& waterStartTime,
                           vector<int>& waterDuration) {
        int n_water = waterStartTime.size(), n_land = landStartTime.size();
        int earliestLandEnd = 1e9, earliestWaterEnd = 1e9;
        for (int i = 0; i < n_water; i++) {
            earliestWaterEnd =
                min(earliestWaterEnd, waterStartTime[i] + waterDuration[i]);
        }
        for (int i = 0; i < n_land; i++) {
            earliestLandEnd =
                min(earliestLandEnd, landStartTime[i] + landDuration[i]);
        }
        int landearliest = 1e9, waterearliest = 1e9;
        for (int i = 0; i < n_land; i++) {
            if (landStartTime[i] <= earliestWaterEnd)
                waterearliest =
                    min(waterearliest, earliestWaterEnd + landDuration[i]);
            else
                waterearliest =
                    min(waterearliest, landStartTime[i] + landDuration[i]);
        }
        for (int i = 0; i < n_water; i++) {
            if (waterStartTime[i] <= earliestLandEnd)
                landearliest =
                    min(landearliest, earliestLandEnd + waterDuration[i]);
            else
                landearliest =
                    min(landearliest, waterStartTime[i] + waterDuration[i]);
        }
        return min(landearliest, waterearliest);
    }
};
