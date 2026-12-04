// P.java  (PROVIDED - DO NOT MODIFY)
abstract class P {
    static int count;
    int id;
    P(int id) { this.id = id; count++; }
    abstract int score(int x);
    String tag() { return "P" + id; }
    public String toString() { return tag() + ":" + score(id); }
}
