


from datetime import datetime

def get_greeting():
    hour = datetime.now().hour
    if hour <12:
        return "Good morning"
    elif hour < 18:
        return "Good afternoon"
    else:
        return "Good evening"
    
def ask_name():
    while True:
        name = input("Enter your name: ").strip()
        if name:
            return name 
        print("Please type something.")
        
def ask_age():
    while True:
        try:
            return int(input("Enter your age: "))
        except ValueError:
            print("That's not a number, try again.")
            
name = ask_name()
age = ask_age()

print(f"{get_greeting()}, {name}!")
print(f"Next year you'll be {age + 1}.")

