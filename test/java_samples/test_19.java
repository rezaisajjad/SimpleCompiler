// Test 9: Deeply Nested Method Calls
class Main {
    public static void main(String[] args) {
        System.out.println(new Chain().start());
    }
}

class Chain {
    public int start() {
        // A chain of object creations and method calls
        return new LinkA().pass(10).pass(20).getResult();
    }
}

class LinkA {
    LinkB link;
    public LinkB pass(int val) {
        System.out.println(val); // Should print 10
        link = new LinkB();
        return link;
    }
}

class LinkB {
    ResultNode link;
    public ResultNode pass(int val) {
        System.out.println(val); // Should print 20
        link = new ResultNode();
        link.setValue(val * 2);
        return link;
    }
}

class ResultNode {
    int finalVal;

    public int setValue(int v) {
        finalVal = v;
        return 0;
    }

    public int getResult() {
        return finalVal; // Should return 40
    }
}