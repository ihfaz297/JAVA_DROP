// Name: ___  Reg: ___
class B implements I, I.Shape, Comparable<B> {
    int side;
    B(int side) { this.side = side; }

    public int calc(int a, int b) { return a * b + BASE - side; } // interface methods MUST be public
    public double area() { return side * side; }
    public String name() { return "Square"; }
    public int compareTo(B o) { return o.side - side; }          // descending
    public String toString() { return "B[" + side + "]"; }
    public boolean equals(Object o) {                              // Object param, not B!
        return o instanceof B && ((B) o).side == side;
    }
}
