class Car {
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
