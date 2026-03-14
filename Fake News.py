import random
# Create lists of subjects ,action ,and places
import random

robot_ai_news = [
    "Local Robot Becomes Class Monitor, Students Shocked!",
    "AI Refuses Homework, Says ‘I Need Motivation First’",
    "Robot Cleans Room but Judges Owner Silently",
    "New AI Learns Procrastination from Humans"
]

coding_news = [
    "Student Codes Overnight, Laptop Asks for Holiday Next Day",
    "Python Code Runs Perfectly… Programmer Wakes Up — It Was a Dream",
    "Coding Bug Promoted to Senior Developer After Surviving 3 Years"
]

student_tech_news = [
    "Smart Fridge Starts Giving Life Advice to Owner",
    "College WiFi Works Fast for 5 Minutes, Scientists Investigating",
    "Student Opens Laptop to Study, Ends Up Watching Tutorials About Studying"
]

# sab lists combine
all_news = robot_ai_news + coding_news + student_tech_news

# while loop
while True:
    print("\n Breaking News:")
    print(random.choice(all_news))

    choice = input("\nAur news chahiye? (yes/no): ")

    if choice.lower() == "no":
        print("News channel band 😄")
        break
