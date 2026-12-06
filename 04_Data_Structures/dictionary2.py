#concession stand program 
menu={"dosa":20,
      "idly":15,
      "vada":15,
      "poori":15,
      "chappathi":20,
      "kesari":20}
cart=[]
total=0
print("----------MENU----------")
for keys,values in menu.items():
    print(f"{keys:10}:${values:.2f}")
print("------------------------")
while True:
    food=input("select an item(q to quit):").lower()
    if food=="q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
print("---------YOUR ORDER--------")
for food in cart:
    total+=menu.get(food)
    print (food,end=" ")
print()
print(f"your total is ${total:.2f}")
