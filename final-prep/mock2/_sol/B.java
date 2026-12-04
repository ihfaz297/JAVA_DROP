// Name: ___  Reg: ___
class B implements I {
    String s;
    int total;
    B(String s) { this.s = s; }

    public String id() { return s.toUpperCase(); }

    class Counter {                  // INNER: needs b.new Counter(), sees B's fields
        int c;
        void inc(int k) { c += k; total += k; }
        int get() { return c; }
    }
    static class Pair {              // STATIC NESTED: new B.Pair(...), no outer object
        int x, y;
        Pair(int x, int y) { this.x = x; this.y = y; }
        int max() { return Math.max(x, y); }
        public String toString() { return "(" + x + "," + y + ")"; }
    }
    int total() { return total; }
    I twin() {
        return new I() {             // anonymous class
            public String id() { return B.this.id() + B.this.id(); }
        };
    }
    String rev() { return new StringBuilder(s).reverse().toString(); }
    int count(char ch) { int k = 0; for (char x : s.toCharArray()) if (x == ch) k++; return k; }
}
