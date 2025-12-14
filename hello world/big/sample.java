// Sample class definition
public class Sample {
    private String message;

    // Constructor
    public Sample() {
        this.message = "Hello, Java!";
    }

    // Method to return a greeting message
    public String greet() {
        return message;
    }

    // Method to add two numbers
    public int addNumbers(int a, int b) {
        return a + b;
    }

    public static void main(String[] args) {
        Sample obj = new Sample();
        System.out.println(obj.greet());
        System.out.println(obj.addNumbers(5, 10));
    }
}
