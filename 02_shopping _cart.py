cart = [

    ["Bread", 60, 2],
    ["Milk", 120, 1],
    ["Eggs", 15, 12],

]

name, price, qty = cart[0]
bread = price * qty
print(f"{name}: Rs. {bread}")    

name, price, qty = cart[1]
milk = price * qty
print(f"{name}: Rs. {milk}")    

name, price, qty = cart[2]
egg = price * qty
print(f"{name}: Rs. {egg}")     

total = bread + milk + egg
print (f"{total} : Rs.{total}")
