using System;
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
