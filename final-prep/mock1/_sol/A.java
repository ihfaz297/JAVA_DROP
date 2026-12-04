// Name: ___  Reg: ___
class A extends P {
    int id;                       // HIDES P.id  (p.id -> P's, x.id -> A's)
    private static int made;      // counts A objects only

    A(int n) {
        super(n);                 // must be first; P.count++ happens here
        this.id = n * 10;
        made++;
    }
    A(int n, int k) {
        this(n + k);              // chaining: counted ONCE, not twice
    }

    int score(int x) { return x * 2 + super.id; }          // abstract impl (package access ok)
    int score(int x, int times) { return score(x) * times; } // overload
    String tag() { return "A" + super.id; }                // override -> P.toString uses it
    static int made() { return made; }
    A next() { return new A(super.id + 1); }
}
