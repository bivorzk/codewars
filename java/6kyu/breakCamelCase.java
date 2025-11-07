class Solution {
  public static String camelCase(String input) {
    StringBuilder result = new StringBuilder();

    for (int i = 0; i < input.length(); i++) {
      char c = input.charAt(i);
      if (Character.isUpperCase(c)) {
        result.append(' ');
      }
      result.append(c);
    }

    return result.toString();
  }

}