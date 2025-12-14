// Sample 
class Sample {
    constructor() {
        this.message = "Hello, JavaScript!";
    }

    // Method to return a greeting message
    greet() {
        return this.message;
    }

    // Function to add two numbers
    addNumbers(a, b) {
        return a + b;
    }
}

// Creating an object
const obj = new Sample();
console.log(obj.greet());
console.log(obj.addNumbers(5, 10));
