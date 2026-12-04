// E.java  (PROVIDED - DO NOT MODIFY)
class E extends Exception {
    int code;
    E(String msg, int code) { super(msg); this.code = code; }
    public String toString() { return "E(" + code + "): " + getMessage(); }
}
