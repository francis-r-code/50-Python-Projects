# Caesar Cipher

A simple console program written in Python to understand functions, operators, and indexes.

To see how I coded the program, check out the [coding session's YouTube video!](https://youtu.be/6zUpAGsYfMQ)

## 🎯 Objective

Create a program that will allow users to specify a string and a Caesar Cipher key so they can:

* Encode a string with a key
* Decode an encoded string with a key
* Brute force an encoded string without the key

## 🔧 Challenges and Learnings

* **Functions:** I noticed a lot of repetitive code could be reused over and over, so I learned how to set up a
  function, call functions within other functions, and allow functions to use arguments to give different outputs to
  make my code simpler.
* **Global variables:** Because I used functions, I learned how to use global variables and how to determine whether a
  variable would be globally used or only locally inside the function.
* **Operators:** Since Caesar Ciphers loop around (for example, if you are on the last letter of the alphabet and the
  key is 2, you must loop back around and start at the first letter since you are at the end of the alphabet), I had to
  learn how to use the modulo operator (%) to find the remainder when dividing, allowing me to implement a looping
  function.
* **Indexes:** This project allowed me to strengthen my skills with indexes since I had to ensure that my result from my
  calculations with the modulo operator gave me the correct letter when encoding or decoding a string.

## 🎥 Demo

https://github.com/user-attachments/assets/734e00f6-b74f-49e5-9644-8d6104d65fc5