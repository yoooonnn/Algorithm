class Solution {
    public int solution(int a, int b) {
        int v1 = Integer.parseInt("" + a + b);
        int v2 = 2 * a * b;
        if (v1 > v2) return v1;
        else return v2;
    }
}