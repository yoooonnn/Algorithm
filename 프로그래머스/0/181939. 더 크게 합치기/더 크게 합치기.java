class Solution {
    public int solution(int a, int b) {
        int v1 = Integer.parseInt(String.valueOf(a) + String.valueOf(b));
        int v2 = Integer.parseInt(String.valueOf(b) + String.valueOf(a));
        if (v1 > v2) return v1;
        else return v2;
    }
}