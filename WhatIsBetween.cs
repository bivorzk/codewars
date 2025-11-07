public class Kata {
  public static int[] Between(int a, int b) {
    // Create an empty array to store the integers between a and b
    int[] result = new int[b - a + 1];

    // Loop through the integers between a and b
    for (int i = 0; a <= b; a++, i++) {
      result[i] = a;
    }

    // Return the result array
    return result;
  }
}