package main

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
