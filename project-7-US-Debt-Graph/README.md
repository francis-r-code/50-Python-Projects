# US Debt Grapher

A program written in Python to work with more complex Matplotlib graphs and learn more about Pandas and requests.

To see how I coded the program, check out the [coding session's YouTube video!](https://youtu.be/V_P2nUfvCWs)

## 🎯 Objective
Create a program that allows users to specify a start and end date and display a graph of the total public U.S. debt for those ranges.

## 🔧 Challenges and Learnings
* **Graph Formatting:** Using Matplotlib, I learned how to add custom scales and formats to my graph, especially since I worked with very large numbers and dates that I had to format as my tickers.
* **Edge Cases:** I had to ensure that users could not enter invalid data or data that the API did not have. I learned more about using try/except cases in while loops, and I learned about using the break statement to exit the while loop when the user typed in a valid input.
* **Pandas Series:** To cast certain columns of my Pandas DataFrame to different types for use in my Matplotlib graph, I learned how to create a Pandas Series out of those columns and use them on my graph's x and y axes.

## 🎥 Demo

*This program requires matplotlib, pandas, and requests to run. To install them, open your terminal and enter the command:*
```
pip install matplotlib pandas requests
```