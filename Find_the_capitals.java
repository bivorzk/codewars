import java.util.ArrayList;
import java.util.List;

public class Kata {
  public static int[] capitals(String s) {
    List<Integer> indices = new ArrayList<>();

    for (int i = 0; i < s.length(); i++) {
      if (Character.isUpperCase(s.charAt(i))) {
        indices.add(i);
      }
    }

    int[] result = new int[indices.size()];
    for (int i = 0; i < indices.size(); i++) {
      result[i] = indices.get(i);
    }

    return result;
  }

}