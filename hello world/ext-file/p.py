import os

# Dictionary containing the extensions and their corresponding Hello World program in each language
programs = {
    '.txt': 'This is a plain text file. It can contain any information but is not executable.',
    '.java': '''public class HelloWorld {
        public static void main(String[] args) {
            System.out.println("Hello, World!");
        }
    }''',
    '.js': '''console.log("Hello, World!");''',
    '.py': '''print("Hello, World!")''',
    '.r': '''print("Hello, World!")''',
    '.c': '''#include <stdio.h>
    int main() {
        printf("Hello, World!\\n");
        return 0;
    }''',
    '.cpp': '''#include <iostream>
    int main() {
        std::cout << "Hello, World!" << std::endl;
        return 0;
    }''',
    '.cs': '''using System;
    class Program {
        static void Main() {
            Console.WriteLine("Hello, World!");
        }
    }''',
    '.jl': '''println("Hello, World!")''',
    '.go': '''package main
    import "fmt"
    func main() {
        fmt.Println("Hello, World!")
    }''',
    '.pl': '''print "Hello, World!\\n";''',
    '.m': '''disp('Hello, World!');''',
    '.kt': '''fun main() {
        println("Hello, World!")
    }''',
    '.php': '''<?php
    echo "Hello, World!";
    ?>''',
    '.rs': '''fn main() {
        println!("Hello, World!");
    }''',
    '.rb': '''puts "Hello, World!"''',
    '.lua': '''print("Hello, World!")''',
    '.ts': '''console.log("Hello, World!");''',
    '.sas': '''data _null_;
        put 'Hello, World!';
    run;''',
    '.hx': '''class Main {
        static function main() {
            trace("Hello, World!");
        }
    }''',
    '.lisp': '''(print "Hello, World!")''',
    '.f': '''program HelloWorld
        print *, "Hello, World!"
    end program HelloWorld''',
    '.scala': '''object HelloWorld {
        def main(args: Array[String]): Unit = {
            println("Hello, World!")
        }
    }''',
    '.as': '''package {
        import flash.display.Sprite;
        public class Main extends Sprite {
            public function Main() {
                trace("Hello, World!");
            }
        }
    }''',
    '.asm': '''section .data
        msg db 'Hello, World!', 0

    section .text
        global _start

    _start:
        mov eax, 4
        mov ebx, 1
        mov ecx, msg
        mov edx, 13
        int 0x80

        mov eax, 1
        xor ebx, ebx
        int 0x80''',
    '.clj': '''(println "Hello, World!")''',
    '.coffee': '''console.log "Hello, World!"''',
    '.dart': '''void main() {
        print("Hello, World!");
    }''',
    '.cbl': '''IDENTIFICATION DIVISION.
    PROGRAM-ID. HelloWorld.
    PROCEDURE DIVISION.
        DISPLAY "Hello, World!".
        STOP RUN. ''',
    '.groovy': '''println "Hello, World!"''',
    '.ex': '''IO.puts "Hello, World!"''',
    '.erl': '''-module(hello).
    -compile([export_all]).

    hello() ->
        io:format("Hello, World!~n").''',
    '.pas': '''program HelloWorld;
    begin
        WriteLn('Hello, World!');
    end.''',
    '.hs': '''main = putStrLn "Hello, World!"''',
    '.swift': '''import Swift
    print("Hello, World!")''',
    '.rkt': '''#lang racket
    (displayln "Hello, World!")''',
    '.ml': '''print_endline "Hello, World!"''',
    '.scm': '''(display "Hello, World!")
    (newline)''',
    '.cr': '''puts "Hello, World!"''',
    '.elm': '''module Main exposing (..)
    import Html exposing (text)

    main = text "Hello, World!"''',
    '.fs': '''printfn "Hello, World!"''',
    '.tcl': '''puts "Hello, World!"''',
    '.vb': '''Module HelloWorld
        Sub Main()
            Console.WriteLine("Hello, World!")
        End Sub
    End Module''',
    '.vala': '''using GLib;

    public class HelloWorld {
        public static void main () {
            stdout.printf ("Hello, World!\\n");
        }
    }''',
    '.adb': '''with Ada.Text_IO;
    procedure HelloWorld is
    begin
        Ada.Text_IO.Put_Line("Hello, World!");
    end HelloWorld;''',
    '.objc': '''#import <Foundation/Foundation.h>

    int main() {
        @autoreleasepool {
            NSLog(@"Hello, World!");
        }
        return 0;
    }'''
}

# Function to create a file and write the corresponding program into it in a specific folder
def create_file(extension, folder_path):
    # Ensure the folder path exists
    if not os.path.exists(folder_path):
        print(f"Folder path {folder_path} does not exist. Please provide a valid path.")
        return
    
    # Check if the extension exists in the programs dictionary
    if extension in programs:
        # Create a file with the specified extension in the given folder
        filename = os.path.join(folder_path, f"hello_world{extension}")
        
        # Write the corresponding program into the file
        with open(filename, 'w') as file:
            file.write(programs[extension])
        print(f"File {filename} created successfully!")
    else:
        print(f"No program found for the {extension} extension.")

# Example usage
folder_path = r"C:\Users\LAKSHMIPATHY\Desktop\New folder (3)"

# Create files for each extension
extensions = [
    '.txt', '.java', '.js', '.py', '.r', '.c', '.cpp', '.cs', '.jl', '.go', '.pl', '.m', '.kt', '.php', '.rs', '.rb', 
    '.lua', '.ts', '.sas', '.hx', '.lisp', '.f', '.scala', '.as', '.asm', '.clj', '.coffee', '.dart', '.cbl', '.groovy', 
    '.ex', '.erl', '.pas', '.hs', '.swift', '.rkt', '.ml', '.scm', '.cr', '.elm', '.fs', '.tcl', '.vb', '.vala', '.adb', '.objc'
]

for ext in extensions:
    create_file(ext, folder_path)
