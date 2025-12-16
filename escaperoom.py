questions = {
	"heist_message": "\nyou are going on a heist, there is  a password that you can’t crack . What is it? A clue is a  meme  that has two digits what is it?",
	"password_4": "\nThere's another password it is 4 letters meme, whats it?",
    "password_3":"There's a password that has 3 digits, you see a police that's name is Jim what's the message?",
    "police": "\nA police see's you what do you do?",
    "password_10": "\nYou see a password it's a 10 digit password what is it?",
    "what_do": "\nWhat do you do?"

}

answers = {
	"six_seven": "67 \n",
    "four_one": "41\n",
    "aura": "aura\n",
    "cool": "cool\n",
    "talk": "Talk with give him to let young pass?\n",
    "pay": "Give him money?\n",
    "jim": "Jim\n",
    "bob": "Bob\n",
    "escaperoom": "Escaperoom\n",
    "take_money": "Take all of the money?\n",
    "take_some": "Take some money and leave\n"
}

wrong = {
	"jail_life": "\nThe police send you to jail for life.",
    "fbi_shot": "\nThe FBI  Shoot's you. You die.",
    "alarm_jail": "\nThe alarm rings and you get in Jail",
    "put_jail": "\nYou got it wrong and they put you in jail",
    "boom": "\nThe time bomb explodes"
}

correct = {
	"move_on": "\nCorrect you move on.",
    "right": "\nYou get it Right",
    "pass": "\nHe let's you pass",
    "escape": "\nYou escape with the money",
    "bomb": "\nYour in but there is a time bomb",
    "run": "\nYou manage to escape",
    "run_money": "\nIt's right! You escape with the money"
}

print(questions["heist_message"])
answer = input(f"a: {answers['six_seven']} or\nb: {answers['four_one']}\nanswer: ")
if answer == "b":
    print(wrong["jail_life"])
    exit(0)
print(correct["move_on"])
print(questions["password_4"])
answer = input(f"a: {answers['aura']} or\nb: {answers['cool']}\nanswer: ")
if answer == "b":
    print(wrong["fbi_shot"])
    exit(0)
print(correct["move_on"])
print(questions["password_3"])
answer = input(f"a: {answers['bob']} or\nb: {answers['jim']}\nanswer: ")
if answer == "a":
    print(wrong["alarm_jail"])
    exit(0)
print(correct["right"])
print(questions["police"])
answer = input(f"a: {answers['talk']} or\nb: {answers['pay']}\nanswer: ")
print(correct["pass"])
if answer == "a":
    print(questions["password_10"])
    answer = input(f"a: {answers['jim']} or\nb: {answers['escaperoom']}\nanswer: ")
    if answer == "a":
        print(wrong["put_jail"])
        exit(0)
    else:
        print(correct["run_money"])

else:
    print(correct["bomb"])
    print(questions["what_do"])
    answer = input(f"a: {answers['take_money']} or\nb: {answers['take_some']}\nanswer: ")
    if answer == "a":
        print(wrong["boom"])
        exit(0)
    else:
        print(correct["run"])
print("THANK YOU FOR PLAYING")
exit(0)



