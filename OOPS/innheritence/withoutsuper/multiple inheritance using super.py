class Amla:
    def __init__(self):
        pass

    def skills(self):
        print("good dancer")


class Nagarjuna:
    def __init__(self):
        pass

    def nagprop(self):
        print("Nagarjuna is having annapurna studios")  # Fixed missing closing quote


# Multiple inheritance: Akhil inherits from both Amla and Nagarjuna
class Akhil(Amla, Nagarjuna):
    pass


a = Akhil()
a.skills()
a.nagprop()

'''
good dancer
Nagarjuna is having annapurna studios
'''
