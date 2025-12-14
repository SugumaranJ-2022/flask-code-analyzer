using System;  // Importing required namespace

// Class definition
class Sample {
    private string message;

    // Constructor
    public Sample() {
        message = "Hello, C#!";
    }

    // Method to return greeting message
    public string Greet() {
        return message;
    }

    // Function to add two numbers
    public int AddNumbers(int a, int b) {
        return a + b;
    }

    static void Main() {
        Sample obj = new Sample();
        Console.WriteLine(obj.Greet());
        Console.WriteLine(obj.AddNumbers(5, 10));
    }
}
