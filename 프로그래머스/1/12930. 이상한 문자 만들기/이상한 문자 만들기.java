class Solution {
    public String solution(String s) {
        String[] words = s.split(" ", -1);
        String[] new_words = new String[words.length];

        for (int j = 0; j < words.length; j++) {
            String word = words[j];
            String newWord = "";

            for (int i = 0; i < word.length(); i++) {
                char ch = word.charAt(i);

                if (i % 2 == 0) {
                    newWord += Character.toUpperCase(ch);
                } else {
                    newWord += Character.toLowerCase(ch);
                }
            }
            new_words[j] = newWord;
        }
        return String.join(" ", new_words);
    }
}