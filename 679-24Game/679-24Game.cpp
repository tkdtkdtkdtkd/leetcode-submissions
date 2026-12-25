// Last updated: 12/25/2026, 4:10:05 PM
class Solution {
public:
    const double EP = 1e-6;

    bool helper(vector<double> cards) {
        int n = cards.size();
        if (n == 1) {
            return abs(cards[0] - 24) < EP;
        }
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                vector<double> new_cards;
                for (int k = 0; k < n; k++) {
                    if (k != i && k != j)
                        new_cards.push_back(cards[k]);
                }
                new_cards.push_back(cards[i] + cards[j]);
                if (helper(new_cards))
                    return true;
                new_cards.pop_back();

                new_cards.push_back(cards[i] - cards[j]);
                if (helper(new_cards))
                    return true;
                new_cards.pop_back();

                new_cards.push_back(cards[j] - cards[i]);
                if (helper(new_cards))
                    return true;
                new_cards.pop_back();

                new_cards.push_back(cards[i] * cards[j]);
                if (helper(new_cards))
                    return true;
                new_cards.pop_back();

                new_cards.push_back(cards[i] / cards[j]);
                if (helper(new_cards))
                    return true;
                new_cards.pop_back();

                new_cards.push_back(cards[j] / cards[i]);
                if (helper(new_cards))
                    return true;
                new_cards.pop_back();
            }
        }
        return false;
    }

    bool judgePoint24(vector<int>& cards) {
        vector<double> dec_cards;
        for (auto card : cards)
            dec_cards.push_back((double)card);
        return helper(dec_cards);
    }
};