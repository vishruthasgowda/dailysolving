import java.util.Arrays;

class Solution {
    public int maxProfit(int n, int[][] edges, int[] score) {
        int[] pre = new int[n];

        // Store prerequisites for every node.
        for (int[] edge : edges) {
            int u = edge[0];
            int v = edge[1];
            pre[v] |= (1 << u);
        }

        int total = 1 << n;
        int[] dp = new int[total];
        Arrays.fill(dp, -1);
        dp[0] = 0;

        for (int mask = 0; mask < total; mask++) {
            if (dp[mask] == -1) {
                continue;
            }

            int position = Integer.bitCount(mask) + 1;

            for (int i = 0; i < n; i++) {
                if ((mask & (1 << i)) != 0) {
                    continue;
                }

                // A node is available only after all prerequisites are processed.
                if ((mask & pre[i]) != pre[i]) {
                    continue;
                }

                int nextMask = mask | (1 << i);
                int profit = dp[mask] + score[i] * position;
                dp[nextMask] = Math.max(dp[nextMask], profit);
            }
        }

        return dp[total - 1];
    }
}
