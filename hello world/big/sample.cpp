#include <iostream>  // Importing required library
using namespace std;

// Sample class definition
class Sample {
public:
    string message;

    // Constructor
    Sample() {
        message = "Hello, C++!";
    }

    // Method to return greeting
    string greet() {
        return message;
    }

    // Function to add two numbers
    int addNumbers(int a, int b) {
        return a + b;
    }
};

int main() {
    Sample obj;  // Creating an object
    cout << obj.greet() << endl;
    cout << obj.addNumbers(5, 10) << endl;
    return 0;
}
