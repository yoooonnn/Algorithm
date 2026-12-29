class Solution {
    public String solution(int[] numLog) {
        StringBuilder sb = new StringBuilder();
        for (int i = 1; i < numLog.length; i++) {
            int change = numLog[i] - numLog[i-1];
            if (change == 1) { sb.append("w"); }
            else if (change == -1) { sb.append("s"); }
            else if (change == 10) { sb.append("d"); }
            else if (change == -10) { sb.append("a"); }
        }
        return sb.toString();
    }
}