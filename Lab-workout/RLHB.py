
# AI generated answers

answer_a = "Python is a programming language."
answer_b = "Python is a snake."

print("Answer A:", answer_a)
print("Answer B:", answer_b)

# Human feedback

feedback = input("Choose the better answer (A or B): ")

if feedback.upper() == "A":
    reward_a = 1
    reward_b = 0

elif feedback.upper() == "B":
    reward_a = 0
    reward_b = 1

else:
    reward_a = 0
    reward_b = 0
    print("Invalid feedback")

print("Answer A Reward:", reward_a)
print("Answer B Reward:", reward_b)
