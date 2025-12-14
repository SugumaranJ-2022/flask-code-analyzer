<?php
class Person {
    private $name;
    private $age;

    public function __construct($name, $age) {
        $this->name = $name;
        $this->age = $age;
    }

    public function getDetails() {
        return "Name: {$this->name}, Age: {$this->age}";
    }
}

$people = [
    new Person("Alice", 25),
    new Person("Bob", 30),
    new Person("Charlie", 35)
];

foreach ($people as $person) {
    echo $person->getDetails() . PHP_EOL;
}
?>
