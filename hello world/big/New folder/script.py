import os

# Directory path
directory = r"C:\Users\LAKSHMIPATHY\Desktop\hello world\big"

# Ensure the directory exists
os.makedirs(directory, exist_ok=True)

# Sample scripts to be saved
scripts = {
    "sample.py": '''# Importing necessary module
import sys

# Sample class definition
class Sample:
    def __init__(self):
        """Constructor method"""
        self.message = "Hello, Python!"

    def greet(self):
        """Returns greeting message"""
        return self.message

    def add_numbers(self, a, b):
        """Adds two numbers"""
        return a + b

# Creating an object of Sample class
obj = Sample()
print(obj.greet())
print(obj.add_numbers(5, 10))
''',

    "sample.js": '''// Sample class definition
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
''',

    "sample.cpp": '''#include <iostream>  // Importing required library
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
''',

    "sample.java": '''// Sample class definition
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
''',

    "sample.rb": '''# Sample class definition
class Sample
    def initialize
        @message = "Hello, Ruby!"
    end

    # Method to return a greeting
    def greet
        @message
    end

    # Method to add two numbers
    def add_numbers(a, b)
        a + b
    end
end

# Creating an object
obj = Sample.new
puts obj.greet
puts obj.add_numbers(5, 10)
''',

    "sample.go": '''package main

import "fmt"

// Struct definition
type Sample struct {
    message string
}

// Method to return greeting
func (s Sample) greet() string {
    return s.message
}

// Function to add two numbers
func addNumbers(a int, b int) int {
    return a + b
}

func main() {
    obj := Sample{message: "Hello, Go!"}
    fmt.Println(obj.greet())
    fmt.Println(addNumbers(5, 10))
}
''',

    "sample.swift": '''import Foundation  // Importing required module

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
''',

    "sample.php": '''<?php
// Class definition
class Sample {
    private $message;

    // Constructor
    public function __construct() {
        $this->message = "Hello, PHP!";
    }

    // Method to return greeting message
    public function greet() {
        return $this->message;
    }

    // Function to add two numbers
    public function addNumbers($a, $b) {
        return $a + $b;
    }
}

// Creating an object
$obj = new Sample();
echo $obj->greet() . "\\n";
echo $obj->addNumbers(5, 10);
?>
''',

    "sample.cs": '''using System;  // Importing required namespace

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
'''
}

# Saving scripts to files
for filename, content in scripts.items():
    file_path = os.path.join(directory, filename)
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)

print(f"All script files have been saved successfully in '{directory}'!")
