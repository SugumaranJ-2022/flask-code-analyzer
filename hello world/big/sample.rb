# Sample class definition
class Sample
    def initialize
        @message = "Hello, Ruby!"
    end

    # Method to return a greeting
    def greet
        @message
    end

    # Method to add two numbers
    def add_numbers(a, b)
        a + b
    end
end

# Creating an object
obj = Sample.new
puts obj.greet
puts obj.add_numbers(5, 10)
