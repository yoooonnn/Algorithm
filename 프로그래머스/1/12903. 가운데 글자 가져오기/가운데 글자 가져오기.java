class Solution {
    public String solution(String s) {
        int len = s.length();
        int len_d = len / 2;
        if (len % 2 == 0) { return s.substring(len_d - 1, len_d + 1); }
        else { return s.substring(len_d, len_d + 1); }
    }
}