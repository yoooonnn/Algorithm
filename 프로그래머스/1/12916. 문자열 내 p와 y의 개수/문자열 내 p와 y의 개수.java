class Solution {
    boolean solution(String s) {
        int p = 0;
        int y = 0;
        
        for (char c: s.toCharArray()) {
            char c_low = Character.toLowerCase(c);
            if (c_low == 'p') { p += 1; }
            if (c_low == 'y') { y += 1; }
        }
        
        if (p == y) { return true; }
        else { return false; }
    }
}