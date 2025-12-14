import Foundation

class Animal {
    var name: String
    var sound: String

    init(name: String, sound: String) {
        self.name = name
        self.sound = sound
    }

    func makeSound() {
        print("\(name) says \(sound)")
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
