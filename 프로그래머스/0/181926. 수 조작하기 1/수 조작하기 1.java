class Solution {
    public int solution(int n, String control) {
        for (int i = 0; i < control.length(); i++) {
            char current = control.charAt(i);
            if (current == 'w') { n += 1; }
            else if (current == 's') { n -= 1; }
            else if (current == 'd') { n += 10; }
            else if (current == 'a') { n -= 10; }
        }
        return n;
    }
}