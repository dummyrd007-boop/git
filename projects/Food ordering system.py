class Restaurant :
    def __init__(self):
        
        self.item=""
        self.itemprice=0
        self.quantity=0
        self.subtotal=0
        self.discount=0
        self.final=0
    def select_item(self):
        print("Select an item from the following:\n 1. Burger (Rs. 100)\n 2. Pizza (Rs. 200)\n 3. Sandwich (Rs. 80)\n")
        choice=int(input("enter a choice: "))
        quantity=int(input("enter quatity: "))
        if choice<0 or choice>3:
            print("Invalid input!")
            return False
        elif choice==1:
            self.item="Burger"
            self.itemprice=100*quantity
        elif choice==2:
            self.item="Pizza"
            self.itemprice=200*quantity
        else:
            self.item="Sandwich"
            self.itemprice=80*quantity

        return True

    def  calculate_bill(self):
        self.subtotal=self.itemprice
        if self.subtotal>=500:
            self.discount=(10/100)*self.subtotal
            self.final=self.subtotal-self.discount
        return True
    def display_bill(self):
        print("Subtotal: ",self.subtotal)
        print("Discount: ",self.discount)
        print("Final bill: ",self.final)

obj=Restaurant()
if obj.select_item():
    if obj.calculate_bill():
        obj.display_bill()


'''
Select an item from the following:
 1. Burger (Rs. 100)
 2. Pizza (Rs. 200)
 3. Sandwich (Rs. 80)

enter a choice: 2
enter quatity: 3
Subtotal:  600
Discount:  60.0
Final bill:  540.0
'''
