class Solution {
    public String solution(String my_string, String overwrite_string, int s) {
        String answer = "";
        for (int i = 0; i < my_string.length(); i++) {
            if (i < s) {
                answer += my_string.charAt(i);
            } else if (i >= s + overwrite_string.length()) {
                answer += my_string.charAt(i);
            } else { answer += overwrite_string.charAt(i - s);}
        }
        
        return answer;
    }
}