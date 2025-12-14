package main
import "fmt"

type Person struct {
	name string
	age  int
}

func newPerson(name string, age int) Person {
	return Person{name: name, age: age}
}

func (p Person) display() {
	fmt.Printf("Name: %s, Age: %d\n", p.name, p.age)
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
