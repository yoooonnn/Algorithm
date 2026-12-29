class Solution {
    public int[] solution(int[] arr, int[][] queries) {
        int[] result = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int[] query = queries[j];
            int min = Integer.MAX_VALUE;
            int s = query[0]; 
            int e = query[1];
            int k = query[2];
            for (int i = s; i < e + 1; i++) {
                if (arr[i] > k && min > arr[i]) { min = arr[i]; }
            }
            result[j] = (min == Integer.MAX_VALUE) ? -1 : min;
        }
        return result;
    }

}