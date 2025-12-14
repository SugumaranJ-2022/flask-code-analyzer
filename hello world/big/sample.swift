import Foundation  // Importing required module

// Class definition
class Sample {
    var message: String

    // Constructor
    init() {
        self.message = "Hello, Swift!"
    }

    // Method to return greeting message
    func greet() -> String {
        return message
    }

    // Function to add two numbers
    func addNumbers(a: Int, b: Int) -> Int {
        return a + b
    }
}

// Creating an object
let obj = Sample()
print(obj.greet())
print(obj.addNumbers(a: 5, b: 10))
