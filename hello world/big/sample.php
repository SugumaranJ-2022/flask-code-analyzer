<?php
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
echo $obj->greet() . "\n";
echo $obj->addNumbers(5, 10);
?>
