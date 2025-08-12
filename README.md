Rule-Based Chatbot
Objective
The main objective of this project is to create a simple rule-based chatbot that responds to user inputs based on predefined rules. Unlike AI chatbots that use machine learning and NLP, this chatbot works purely on if-else conditions and keyword matching.

Introduction
A rule-based chatbot is a conversational program that follows fixed patterns of responses. It does not learn from data but instead relies on hard-coded rules to match user input with appropriate replies. Such chatbots are widely used for FAQs, customer support, and basic conversational tasks.

In this project, we use Python’s if-else structure to detect keywords and respond accordingly.

Features
Responds to greetings like “hi”, “hello”, “hey”.

Introduces itself when asked about its name.

Answers “How are you?” with a fixed response.

Displays the current date and time.

Provides help instructions.

Ends the conversation when the user types “bye”.

Gives a fallback message if no rule matches.

Technology Used
Programming Language: Python

Modules:

datetime – to display current date and time.

IDE: Visual Studio Code

How It Works
The program runs in a loop, continuously taking user input.

The input is converted to lowercase to avoid case sensitivity issues.

The chatbot checks the input against predefined rules using if-elif-else statements.

If a keyword matches, the corresponding response is printed.

If no match is found, a default “I don’t understand” message is shown.

The loop ends when the user types “bye”.

Advantages
Simple and easy to understand.

Does not require large datasets or complex algorithms.

Fast execution because it uses direct conditional checks.

Limitations
Cannot handle complex or unpredictable questions.

Responses are fixed and do not improve over time.

Needs manual updating to add new rules.

