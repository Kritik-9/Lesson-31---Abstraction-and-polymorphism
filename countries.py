class India:
    def capital(self):
        print("India's capital is New Delhi.")
    def lang(self):
        print("India's most widely spoken language is Hindi.")
    def type(self):
        print("India is a developing country.")
class USA:
    def capital(self):
        print("USA's capital is Washington D.C.")
    def lang(self):
        print("USA's most widely spoken language is English.")
    def type(self):
        print("USA is a developed country.")
ob1 = India()
ob2 = USA()
for ob in (ob1,ob2):
    ob.capital()
    ob.lang()
    ob.type()
    print(" ")