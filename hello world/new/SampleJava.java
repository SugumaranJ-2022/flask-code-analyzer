import java.util.ArrayList;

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
