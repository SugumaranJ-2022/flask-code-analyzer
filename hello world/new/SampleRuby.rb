class Book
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
