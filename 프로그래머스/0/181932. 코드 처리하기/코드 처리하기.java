class Solution {
    public String solution(String code) {
        StringBuilder sb = new StringBuilder();
        int mode = 0;
        for (int idx = 0; idx < code.length(); idx++) {
            if (mode == 0) {
                if (code.charAt(idx) != '1') {
                    if (idx % 2 == 0) { sb.append(code.charAt(idx)); }
                } else { mode = 1; }
            } else {
                if (code.charAt(idx) != '1') {
                    if (idx % 2 != 0) { sb.append(code.charAt(idx)); }
                } else { mode = 0; }
            }
        }
        return sb.length() == 0 ? "EMPTY" : sb.toString();
    }
}
