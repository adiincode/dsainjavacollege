
class Solution {
public:
    long long minimumCost(vector<int>& nums,
                          vector<int>& cost, int k) {

        int n = nums.size();

        vector<long long> P(n), Q(n);

        P[0] = nums[0];
        Q[0] = cost[0];

        // Build prefix sums
        for (int i = 1; i < n; i++) {
            P[i] = P[i - 1] + nums[i];
            Q[i] = Q[i - 1] + cost[i];
        }

        vector<long long> dp(n, LLONG_MAX);

        // Calculate minimum cost for internal boundaries
        for (int i = 0; i < n - 1; i++) {

            // First subarray
            dp[i] = P[i] * Q[i]
                  + 1LL * k * Q[n - 1]
                  - 1LL * k * Q[i];

            // Previous partition boundary
            for (int j = 0; j < i; j++) {

                long long curr =
                    dp[j]
                    + P[i] * (Q[i] - Q[j])
                    + 1LL * k * Q[n - 1]
                    - 1LL * k * Q[i];

                dp[i] = min(dp[i], curr);
            }
        }

        // Case: No internal partition
        long long ans =
            P[n - 1] * Q[n - 1]
            + 1LL * k * Q[n - 1];

        // Calculate the final subarray
        for (int j = 0; j < n - 1; j++) {

            long long curr =
                dp[j]
                + P[n - 1] * (Q[n - 1] - Q[j])
                + 1LL * k * Q[n - 1];

            ans = min(ans, curr);
        }

        return ans;
    }
};
