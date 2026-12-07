day=input("enter: ")
match day:
  case "m":
    print("Monday")

  case "t":
    print("Tuesday")
  case "w":
    print("Wednesday")
  case _:
    print("invalid")
