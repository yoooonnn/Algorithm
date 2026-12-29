import java.util.ArrayList;

class Solution {
    public int[] solution(int l, int r) {
        ArrayList<Integer> answer = new ArrayList<>();
        for (int i = l; i <= r; i++) {
            boolean isTrue = true;
            String i_str = String.valueOf(i);
            for (int j = 0; j < i_str.length(); j++) {
                if (i_str.charAt(j) != '5' && i_str.charAt(j) != '0') {
                    isTrue = false;
                    break;
                }
            }
            if (isTrue) { answer.add(i); }
        }
        if (answer.size() == 0) { answer.add(-1); }
        return answer.stream().mapToInt(Integer::intValue).toArray();
    }
}