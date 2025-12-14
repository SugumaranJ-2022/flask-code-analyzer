import os

# Directory to save the files
save_dir = r"C:\Users\LAKSHMIPATHY\Desktop\new"

# Ensure the directory exists
os.makedirs(save_dir, exist_ok=True)

# Dictionary containing file names and corresponding code
code_files = {
    "SampleJava.java": '''import java.util.ArrayList;

class Person {
    private String name;
    private int age;

    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }

    public void displayInfo() {
        System.out.println("Name: " + name + ", Age: " + age);
    }

    public int getAge() {
        return age;
    }
}

public class SampleJava {
    public static void main(String[] args) {
        ArrayList<Person> people = new ArrayList<>();
        people.add(new Person("Alice", 25));
        people.add(new Person("Bob", 30));
        people.add(new Person("Charlie", 35));

        for (Person p : people) {
            p.displayInfo();
        }

        Person oldest = people.get(0);
        for (Person p : people) {
            if (p.getAge() > oldest.getAge()) {
                oldest = p;
            }
        }
        System.out.println("Oldest Person: " + oldest.getAge());
    }
}
''',

    "SamplePython.py": '''import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def circumference(self):
        return 2 * math.pi * self.radius

circles = [Circle(3), Circle(5), Circle(7)]
for i, circle in enumerate(circles):
    print(f"Circle {i+1}: Radius={circle.radius}, Area={circle.area()}, Circumference={circle.circumference()}")
''',

    "SampleCpp.cpp": '''#include <iostream>
#include <vector>
using namespace std;

class Student {
private:
    string name;
    int score;

public:
    Student(string n, int s) {
        name = n;
        score = s;
    }

    void display() {
        cout << "Name: " << name << ", Score: " << score << endl;
    }

    int getScore() {
        return score;
    }
};

int main() {
    vector<Student> students;
    students.push_back(Student("Alice", 85));
    students.push_back(Student("Bob", 90));
    students.push_back(Student("Charlie", 78));

    for (Student s : students) {
        s.display();
    }

    return 0;
}
''',

    "SampleJavaScript.js": '''class Car {
    constructor(brand, model, year) {
        this.brand = brand;
        this.model = model;
        this.year = year;
    }

    getCarInfo() {
        return `${this.year} ${this.brand} ${this.model}`;
    }
}

let cars = [
    new Car("Toyota", "Corolla", 2020),
    new Car("Honda", "Civic", 2019),
    new Car("Ford", "Mustang", 2021)
];

cars.forEach(car => console.log(car.getCarInfo()));
''',

    "SampleRuby.rb": '''class Book
  attr_accessor :title, :author

  def initialize(title, author)
    @title = title
    @author = author
  end

  def details
    "Title: #{@title}, Author: #{@author}"
  end
end

books = [
  Book.new("The Great Gatsby", "F. Scott Fitzgerald"),
  Book.new("1984", "George Orwell"),
  Book.new("To Kill a Mockingbird", "Harper Lee")
]

books.each { |book| puts book.details }
''',

    "SampleGo.go": '''package main
import "fmt"

type Person struct {
	name string
	age  int
}

func newPerson(name string, age int) Person {
	return Person{name: name, age: age}
}

func (p Person) display() {
	fmt.Printf("Name: %s, Age: %d\\n", p.name, p.age)
}

func main() {
	people := []Person{
		newPerson("Alice", 25),
		newPerson("Bob", 30),
		newPerson("Charlie", 35),
	}

	for _, p := range people {
		p.display()
	}
}
''',

    "SampleSwift.swift": '''import Foundation

class Animal {
    var name: String
    var sound: String

    init(name: String, sound: String) {
        self.name = name
        self.sound = sound
    }

    func makeSound() {
        print("\\(name) says \\(sound)")
    }
}

let animals = [
    Animal(name: "Dog", sound: "Woof"),
    Animal(name: "Cat", sound: "Meow"),
    Animal(name: "Cow", sound: "Moo")
]

for animal in animals {
    animal.makeSound()
}
''',

    "SamplePHP.php": '''<?php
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
''',

    "SampleCSharp.cs": '''using System;
using System.Collections.Generic;

class Person {
    public string Name { get; set; }
    public int Age { get; set; }

    public Person(string name, int age) {
        Name = name;
        Age = age;
    }

    public void DisplayInfo() {
        Console.WriteLine($"Name: {Name}, Age: {Age}");
    }
}

class Program {
    static void Main() {
        List<Person> people = new List<Person> {
            new Person("Alice", 25),
            new Person("Bob", 30),
            new Person("Charlie", 35)
        };

        foreach (Person p in people) {
            p.DisplayInfo();
        }
    }
}
'''
}

# Writing the code to files
for file_name, code in code_files.items():
    file_path = os.path.join(save_dir, file_name)
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(code)

print(f"Files saved successfully in {save_dir}")
