// Last updated: 12/25/2026, 4:06:35 PM
class Solution {
public:
    double maxAverageRatio(vector<vector<int>>& classes, int extraStudents) {
        int n = classes.size();
        priority_queue<pair<double, pair<int, int>>> pq;

        function<double(int, int)> get_gain = [&](int pass,
                                                  int total) -> double {
            return (double)(pass + 1) / (total + 1) - (double)pass / total;
        };

        for (auto& cless : classes) {
            int pass = cless[0], total = cless[1];
            double gain = get_gain(pass, total);
            pq.push({gain, {pass, total}});
        }

        while (extraStudents--) {
            auto [gain, cless] = pq.top();
            pq.pop();
            int pass = cless.first, total = cless.second;
            double new_gain = get_gain(pass+1, total+1);
            pq.push({new_gain, {pass+1, total+1}});
        }

        double sum = 0;
        while (!pq.empty()) {
            auto [gain, cless] = pq.top();
            pq.pop();
            int pass = cless.first, total = cless.second;
            sum += (double)pass / total;
        }
        return (double)sum / n;
    }
};