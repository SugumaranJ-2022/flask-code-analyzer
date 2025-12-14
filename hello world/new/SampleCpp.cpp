#include <iostream>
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
