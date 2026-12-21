class Solution {
    private int count = 0;

    public int totalNQueens(int n) {
        backtrack(0, n, 0, 0, 0);
        return count;
    }

    // cols: occupied columns
    // diag1: occupied \\ diagonals (shifted left each row)
    // diag2: occupied / diagonals (shifted right each row)
    private void backtrack(int row, int n, int cols, int diag1, int diag2) {
        if (row == n) {
            count++;
            return;
        }

        int full = (1 << n) - 1;
        int available = full & ~(cols | diag1 | diag2);

        while (available != 0) {
            int bit = available & -available;
            available &= available - 1;

            backtrack(
                row + 1,
                n,
                cols | bit,
                ((diag1 | bit) << 1) & full,
                (diag2 | bit) >> 1
            );
        }
    }
}
