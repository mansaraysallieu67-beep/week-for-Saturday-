def process_student():
     name = input("Enter your name: ")
     score1 = float(input("Enter your score for subject 1: "))
     score2 = float(input("Enter your score for subject 2: "))
     score3 = float(input("Enter your score for subject 3: "))
     total = score1 + score2 + score3
     average = total / 3
     print("\n--- Student Results ---")
     print("Name: ", name)
     print("Total Score: ", total)
     print("Average Score: ",round(average, 2))
     print("Grade: ", name)
     print("-------------------------------\n")
     def main():
         while True:
             process_student()

             choice = input("Click if you want to enter another student choice? (yes/no):").lower()
             if choice != "yes" :
                 print("System exiting...")
                 break


def check_status(total):
    if total >= 60:
        return ""
