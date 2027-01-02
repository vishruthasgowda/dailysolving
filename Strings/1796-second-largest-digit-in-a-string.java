class Solution {
    public int secondHighest(String s) {
        boolean[] digits = new boolean[10];

        for (char ch : s.toCharArray()) {
            if (Character.isDigit(ch)) {
                digits[ch - '0'] = true;
            }
        }

        int count = 0;

        for (int i = 9; i >= 0; i--) {
            if (digits[i]) {
                count++;

                if (count == 2) {
                    return i;
                }
            }
        }

        return -1;
    }
}
