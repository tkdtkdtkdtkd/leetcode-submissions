// Last updated: 12/25/2026, 4:09:28 PM
#include <stack> // Required for std::stack
#include <utility> // Required for std::pair

// The StockSpanner class calculates the span of a stock's price.
// The span is defined as the maximum number of consecutive days
// (starting from today and going backward) for which the price of the stock
// was less than or equal to the price of the stock on the current day.
class StockSpanner {
public:
    // A stack to store pairs of {price, index}.
    // The stack will maintain elements such that prices are in decreasing order
    // from bottom to top. This allows us to quickly find the nearest
    // greater element to the left.
    std::stack<std::pair<int, int>> st;

    // A counter to keep track of the logical index for each incoming price.
    // It starts at -1 so that the first price (at index 0) can correctly
    // calculate its span if it's the first element or the largest so far.
    int current_index;

    // Constructor initializes the current_index.
    StockSpanner() {
        current_index = -1; 
    }
    
    // The next method calculates and returns the span for the given price.
    int next(int price) {
        // Increment the index for the current price.
        // This 'current_index' acts as the 0-based position of the price
        // in the sequence of calls to 'next()'.
        current_index++;

        // While the stack is not empty AND the price at the top of the stack
        // is less than or equal to the current price, pop elements.
        // This ensures that the stack only contains elements that are
        // strictly greater than the current price, or it becomes empty.
        while (!st.empty() && st.top().first <= price) {
            st.pop();
        }

        int span; // Variable to store the calculated span

        // After popping, check the state of the stack to determine the span.
        if (st.empty()) {
            // If the stack is empty, it means all previous prices were
            // less than or equal to the current price.
            // The span is the total number of elements seen so far,
            // which is (current_index + 1) because current_index is 0-based.
            span = current_index + 1; 
        } else {
            // If the stack is not empty, st.top() now contains the
            // {price, index} of the first element to the left that is
            // strictly greater than the current price.
            // The span is the difference between the current price's index
            // and the index of that greater element.
            span = current_index - st.top().second;
        }

        // Push the current price and its index onto the stack.
        // This maintains the monotonic decreasing property of the stack.
        st.push({price, current_index});

        // Return the calculated span.
        return span;
    }
};

/**
 * Your StockSpanner object will be instantiated and called as such:
 * StockSpanner* obj = new StockSpanner();
 * int param_1 = obj->next(price);
 */
