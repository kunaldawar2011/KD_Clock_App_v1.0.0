import time 
import colorama
from colorama import Fore, Back
name = input("enter your name: ")
print(Fore.CYAN + "welcome", name + Fore.RESET)
print(Fore.GREEN + "we made a KD time clock V1.0.0" + Fore.RESET)
while True:
  Menu = "Menu"
  print(Fore.WHITE, Back.BLUE + Menu.center(56, "=") + Fore.RESET, Back.RESET)
  print("1. show todays time in 24 hrs format")
  print("2. show todays time in 12 hrs format")
  print("3. show today's date, month, year")
  print("4. set a timer")
  print("5. set a stopwatch")
  print("6. EXIT")
  ques1 = int(input("enter in number: "))
  match ques1:
    case 1:
      print(Fore.YELLOW + "today's time is in 24 hours format = " + Fore.RESET + Fore.GREEN + time.strftime("%H-%M-%S"))
    case 2:
      print(Fore.YELLOW + "today's time is in 12 hours format = " + Fore.RESET + Fore.GREEN + time.strftime("%I-%M-%S") + Fore.RESET)
    case 3:
      print(Fore.MAGENTA + "today's calander is = ", time.strftime("%d-%m-%Y") + Fore.RESET)
    case 4:
      time1 = int(input("how much seconds?\n}}}: "))
      print("ok can we start timer type yes or no", time1)
      ques2 = input("type yes or no: ")
      if ques2 == "yes":
        print("timer started")
        for i in range(time1, 0, -1):
          print(Fore.GREEN + str(i))
          time.sleep(1)
          
        print(Fore.RED + Back.YELLOW + "Time over!!!" + Fore.RESET)
      elif ques2 == "no":
        print("ok")
      else:
        print("invalid input")
    case 5:
      ask = input("do you want to start a stopwatch: ")
      if ask == "yes":
        print("stopwatch started press enter to stop it")
        stopwatch1 = time.time()
        input()
        stopwatch2 = time.time()
        taken = stopwatch2 - stopwatch1
        print(Fore.CYAN + "time taken", round(taken, 2), "seconds"+ Fore.RESET)
      else:
        print("invalid input")
    case 6:
      exit = input(Fore.RED + Back.YELLOW + "do you want to exit?\n)}: " + Fore.RESET + Back.RESET)
      if exit == "yes":
        print("exiting...")
        break
      elif exit == "no":
        print("ok!")
    case _:
        print("invalid input")