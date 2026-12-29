import java.util.Arrays;

class Solution {
    public int[] solution(int[] num_list) {
        int[] newArr = Arrays.copyOf(num_list, num_list.length + 1);
        int prev = num_list[num_list.length - 2];
        int last = num_list[num_list.length - 1];
        newArr[newArr.length - 1] = last > prev ? last - prev : last * 2;
        return newArr;
    }
}