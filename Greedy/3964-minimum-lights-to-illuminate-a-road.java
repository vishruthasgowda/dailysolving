class Solution {
    public int minLights(int[] lights) {
        int n = lights.length;
        int[] diff = new int[n + 1];

        // Mark coverage of existing bulbs
        for (int i = 0; i < n; i++) {
            int v = lights[i];

            if (v > 0) {
                int left = (int) Math.max(0L, (long) i - v);
                int right = (int) Math.min(n - 1L, (long) i + v);

                diff[left]++;
                diff[right + 1]--;
            }
        }

        // Find positions already illuminated
        boolean[] visible = new boolean[n];
        int active = 0;

        for (int i = 0; i < n; i++) {
            active += diff[i];
            visible[i] = active > 0;
        }

        // Greedy: Install minimum additional bulbs
        int count = 0;
        int i = 0;

        while (i < n) {
            if (visible[i]) {
                i++;
            } else {
                count++;

                // Place bulb as far right as possible
                int position = Math.min(i + 1, n - 1);

                // This bulb covers position-1 to position+1
                i = position + 2;
            }
        }

        return count;
    }
}
