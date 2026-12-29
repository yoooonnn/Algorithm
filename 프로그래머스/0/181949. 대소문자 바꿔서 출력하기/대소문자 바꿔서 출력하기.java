import java.util.Scanner;

public class Solution {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s_str = sc.next();
    
        char[] s_char = s_str.toCharArray();
        
        for (char s: s_char) {
            if (Character.isLowerCase(s)) { System.out.print(Character.toUpperCase(s)); }
            else { System.out.print(Character.toLowerCase(s));}
        }
        
    }
}