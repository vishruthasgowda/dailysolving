import java.util.HashMap;

class Solution {
    public String kthDistinct(String[] arr, int k) {
        HashMap<String, Integer> map = new HashMap<>();

        // Count the frequency of each string.
        for (String s : arr) {
            map.put(s, map.getOrDefault(s, 0) + 1);
        }

        // Return the kth string that appears exactly once, preserving array order.
        for (String s : arr) {
            if (map.get(s) == 1) {
                k--;
                if (k == 0) {
                    return s;
                }
            }
        }

        return "";
    }
}
