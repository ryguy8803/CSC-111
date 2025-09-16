#set's score to 0
score = 0

#intro statement
print("""This program is an implementation of the Rosenberg
Self-Esteem Scale. This program will show you ten
statements that you could possibly apply to yourself.
Please rate how much you agree with each of the
statements by responding with one of these four letters:

D means you strongly disagree with the statement.
d means you disagree with the statement.
a means you agree with the statement.
A means you strongly agree with the statement.
""")

#lists for all the questions and user inputs
user_inputs = []
input_list = ["I feel that I am a person of worth, at least on an equal plane with others.",
"I feel that I have a number of good qualities.",
"All in all, I am inclined to feel that I am a failure.",
"I am able to do things as well as most other people.",
"I feel I do not have much to be proud of.",
"I take a positive attitude toward myself.",
"On the whole, I am satisfied with myself.",
"I wish I could have more respect for myself.",
"I certainly feel useless at times.",
"At times I think I am no good at all."]

#iterates through each question and gets input
for item in input_list:
    user_input = input(f"{item} ")
    user_inputs.append(user_input)

#grades all positive questions
positive_answers = [0, 1, 3, 5, 6]
for index in positive_answers:
    item = user_inputs[index]
    if item == "D":
        score += 0
    if item == "d":
        score += 1
    if item == "a":
        score += 2
    if item == "A":
        score += 3

#grades all negitive questions
negitive_answers = [2, 4, 7, 8, 9]
for index in negitive_answers:
    item = user_inputs[index]
    if item == "D":
        score += 3
    if item == "d":
        score += 2
    if item == "a":
        score += 1
    if item == "A":
        score += 0

#prints score
print(score)
print("A score below 15 may indicate problematic low self-esteem.")
