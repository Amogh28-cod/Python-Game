import random
import pyttsx3
import sys   # ✅ Needed for sys.exit()
from difflib import SequenceMatcher
import wikipedia
from quiz_data import data_for_quiz
import time
# Function to speak text aloud

data_for_cartoon = [
        # Doraemon (about 35–40 questions)
    {"question": "Who created Doraemon?", "answer": "Fujiko F. Fujio"},
    {"question": "What is Doraemon’s favorite food?", "answer": "Doracake"},
    {"question": "Who is Nobita’s best friend?", "answer": "Doraemon"},
    {"question": "What gadget helps Nobita travel through time?", "answer": "Time Machine"},
    {"question": "What is Doraemon’s sister’s name?", "answer": "Dorami"},
    {"question": "Which gadget makes Nobita invisible?", "answer": "Invisible Cloth"},
    {"question": "What is Gian’s real name?", "answer": "Takeshi Goda"},
    {"question": "Who is Shizuka’s favorite hobby?", "answer": "Playing violin"},
    {"question": "Which gadget allows flying?", "answer": "Take-copter"},
    {"question": "What is Suneo’s main trait?", "answer": "Boasting"},
    {"question": "Which gadget lets Nobita go anywhere instantly?", "answer": "Anywhere Door"},
    {"question": "What is Doraemon afraid of?", "answer": "Mice"},
    {"question": "What is Nobita’s weakness in school?", "answer": "Zero Marks"},
    {"question": "Which gadget lets Nobita shrink?", "answer": "Small Light"},
    {"question": "What is Dorami’s favorite food?", "answer": "Melon bread"},
    {"question": "Which gadget lets Nobita duplicate himself?", "answer": "Copy Robot"},
    {"question": "What is Gian’s favorite activity?", "answer": "Singing"},
    {"question": "Which gadget lets Nobita predict the future?", "answer": "Future Diary"},
    {"question": "What is Doraemon’s pocket called?", "answer": "4D Pocket"},
    {"question": "Which gadget lets Nobita breathe underwater?", "answer": "Underwater Pump"},
    # … add ~15–20 more Doraemon questions

    # Shinchan (about 35–40 questions)
    {"question": "Who created Shinchan?", "answer": "Yoshito Usui"},
    {"question": "What is Shinchan’s full name?", "answer": "Shinnosuke Nohara"},
    {"question": "What is Shinchan’s sister’s name?", "answer": "Himawari Nohara"},
    {"question": "What is Shinchan’s father’s name?", "answer": "Hiroshi Nohara"},
    {"question": "What is Shinchan’s mother’s name?", "answer": "Misae Nohara"},
    {"question": "What is Shinchan’s dog’s name?", "answer": "Shiro"},
    {"question": "What is Shinchan’s favorite snack?", "answer": "Chocobi"},
    {"question": "Which toy does Himawari love?", "answer": "Jewels"},
    {"question": "What is Shinchan’s kindergarten teacher’s name?", "answer": "Ms. Yoshinaga"},
    {"question": "What is Shinchan’s best friend’s name?", "answer": "Kazama"},
    {"question": "What is Shinchan’s favorite superhero?", "answer": "Action Kamen"},
    {"question": "What is Shinchan’s favorite dance?", "answer": "Butt dance"},
    {"question": "What is Shinchan’s favorite TV show?", "answer": "Action Kamen Show"},
    {"question": "What is Shinchan’s favorite animal?", "answer": "Elephant"},
    {"question": "What is Shinchan’s favorite hobby?", "answer": "Annoying his mom"},
    {"question": "What is Shinchan’s favorite color?", "answer": "Red"},
    {"question": "What is Shinchan’s favorite sport?", "answer": "Soccer"},
    {"question": "What is Shinchan’s favorite drink?", "answer": "Milk"},
    {"question": "What is Shinchan’s favorite holiday?", "answer": "New Year"},
    # … add ~15–20 more Shinchan questions

    # Oggy and the Cockroaches (10–15 questions)
    {"question": "What is Oggy’s favorite activity?", "answer": "Watching TV"},
    {"question": "What are the names of the three cockroaches?", "answer": "Joey, Dee Dee, Marky"},
    {"question": "What is Oggy’s cousin’s name?", "answer": "Jack"},
    {"question": "Which cockroach is the leader?", "answer": "Joey"},
    {"question": "Which cockroach loves to eat?", "answer": "Dee Dee"},
    {"question": "Which cockroach is tall and lazy?", "answer": "Marky"},
    {"question": "What is Oggy’s house color?", "answer": "Blue"},
    {"question": "What is Jack’s personality?", "answer": "Aggressive"},
    {"question": "What is Oggy’s favorite food?", "answer": "Fish"},
    {"question": "What is Oggy’s main enemy?", "answer": "Cockroaches"},
    {"question": "What is Oggy’s favorite pastime?", "answer": "Sleeping"},
    {"question": "What is Jack’s favorite hobby?", "answer": "Weightlifting"},
    {"question": "What is Oggy’s favorite holiday?", "answer": "Christmas"},
    {"question": "What is Oggy’s favorite sport?", "answer": "Boxing"},
    {"question": "What is Oggy’s favorite drink?", "answer": "Juice"},
]

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

print("Welcome Sir in Quiz Game Please select your game from Following")
speak("Welcome Sir in Quiz Game Please select your game from Following")
print("A general Knowledge game or ,"\
      "a doraemon and schinchan game?")
speak("A general Knowledge game or a doraemon and schinchan game?")
user_input = input("enter your reply: ")

total_question = 0
score = 0

def know_more(q):
    try:
        result = wikipedia.summary(q["answer"], sentences=1)
        print(result)
        speak(result)
    except wikipedia.exceptions.DisambiguationError as e:
        print(f"Too many results for {q['answer']}, please be more specific.")
        speak(f"Too many results for {q['answer']}, please be more specific.")
    except wikipedia.exceptions.PageError:
        print(f"Sorry, no page found for {q['answer']}.")
        speak(f"Sorry, no page found for {q['answer']}.")
    except Exception as e:
        print(f"Could not fetch info: {e}")
        speak("Sorry sir, I could not fetch more information right now.")



# Feedback function
def ratting():
    print("sorry sir kindly tell us what can we improve")
    feedback = input("Enter what can we improve: ")
    print("Thank you sir! we will work on your feedback")
    sys.exit()   # ✅ End program after feedback

def cartoon_questions():
    global total_question, score
    global answer_real
    global response
    questions = random.choice(data_for_cartoon)   # pick a random cartoon question
    time.sleep(1)
    print(f"Question: {questions['question']}")
    speak(f"Your question is: {questions['question']}")
    total_question += 1
    answer_real = questions['answer']
    response = input("Enter your answer: ")

    if response.lower() in ["stop", "exit", "end"]:
        print("Ok sir, I hope you enjoy our service")
        print("Your score is:", score, "and total question is:", total_question)
        print("Please give us rating out of 5")
        rating_input = int(input("Enter your rating sir: "))
        bad_review = 3

        if rating_input <= bad_review:
            ratting()   # Calls feedback and exits
        else:
            sys.exit()
    

    # ✅ Correct answer check
    if response.lower() == answer_real.lower():
        print("Your answer is correct✅")
        speak("Your answer is correct sir.")
        score += 1

    # ✅ Incorrect answer check
    elif response.lower() != answer_real.lower():
        print("Incorrect answer, answer was:\n", answer_real)   # two-line format
        speak(f"{answer_real} is the correct answer sir.")
        score -= 1

    # ✅ Optional fallback (if needed)
    else:
        print("I can't understand that because I'm just statement-based for that you should have to pay $5 to Amogh so he can make that.")
        speak("Sorry sir, I could not understand your answer.")

  # ✅ End program after rating



# General knowledge function
def general_know():
    global total_question, score
    global q
    q = random.choice(data_for_quiz)
    time.sleep(1)
    print("Question:", q["question"])
    speak("Your question is " + q["question"])
    total_question += 1
    answer = input("enter your answer sir: ")
    correct_answer = q["answer"]


    # ✅ Stop condition
    if answer.lower() in ["stop", "exit", "end"]:
        print("Ok sir, I hope you enjoy our service")
        print("Your score is:", score, "and total question is:", total_question)
        print("Please give us rating out of 5")
        rating_input = int(input("Enter your rating sir: "))
        bad_review = 3
        if rating_input <= bad_review:
            ratting()   # Calls feedback and exits
        else:
            sys.exit()  # ✅ End program after rating

    # ✅ Answer checking
    if answer == q["answer"]:
        print("Your answer is correct✅")
        speak("Your answer is correct sir.")
        speak(f"Do you want to know more about {q['answer']}?")
        score += 1
        reply = input("Enter your reply sir yes/no:")
        if reply.lower() == "yes":
            know_more(q)
        else:
            return
    elif is_close(answer, correct_answer):
        print(f"oh! so close. Answer is {correct_answer}")
        speak(f"oh! so close. Answer is {correct_answer}")
        score+= 0.5
    else:
        print("Incorrect answer, answer was", q["answer"])
        speak(f"{q['answer']} is the correct answer sir.")
        score -= 1

    # ✅ Special encouragement
    if score == 5:
        print("Superb👊🏼 You answered 5 questions correctly! keep going")
        speak("Superb👊🏼 You answered 5 questions correctly! keep going") 


def is_close(answer , correct_answer, thresholds= 0.7):
         ratio = SequenceMatcher(None, answer.lower(), correct_answer.lower()).ratio()
         return ratio >= thresholds

def is_spell(user_input, response_text, thresholds=0.5):
    ratio_two = SequenceMatcher(None, user_input.lower(),response_text.lower()).ratio()
    return ratio_two>= thresholds

def is_near(user_input, other_response, thresholds=0.5):
    ratio_two = SequenceMatcher(None, user_input.lower(),other_response.lower()).ratio()
    return ratio_two>= thresholds

def small_mistake(response, answer_real, thresholds=0.5):
    ratio_three = SequenceMatcher(None,response.lower(),answer_real).ratio()
    return ratio_three>= thresholds
# ✅ Game selection

other_response = "a doraemon or schinchan game"
response_text = "a general knowledge game"
if user_input.lower() == response_text:
    while True:
        general_know()

elif is_spell(user_input, response_text):
    while True:
        general_know()

elif user_input.lower() in ['stop', 'exit', 'end']:
    print("ok good bye sir, Have A nice day sir")
    sys.exit()
elif user_input.lower() == "a cartoon knowledge game":
    while True:
        cartoon_questions()
elif is_near(user_input, other_response):
    while True:
        cartoon_questions()
        global answer_real
elif small_mistake(user_input, answer_real):
    while True:
        cartoon_questions()       
else:
    print("I can't understand that because I'm just statement-based,"\
    " for that you should have to pay $5 to Amogh so he can make that")
