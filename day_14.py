# class camera:
#   def photo(self):
#      print("Taking photo")
# class music:
#    def music_play(self):
#        print("Playing music")
# class smartphone(camera,music):
#     def method(self):
#        print("click picture or turn on music")

# s=smartphone()
# s.method()
# s.photo()
# s.music_play()


# class grandfather:
#       def scold(self):
#           print("Grand pa is scolding!")
# class father(grandfather):
#      def angry(self):
#           print("Father is getting angry!")
# class son(father):
#      def cry(self):
#          print("Son is crying!")
# class grand_son(son):
#       def notborn(self):
#           print("Out of coverage n/w area!")
# g = grand_son()
# g.notborn()
# g.scold()
# g.angry()
# g.cry()



# class Father:
#   def asserts(self):
#       print("My whole asserts belongs to my two children with 50% of share on every assert.")
# class daughter(Father):
#     def accept(self):
#         print("I accepted !")
# class son (Father):
#     def Agree(self):
#         print("I agree!")
# d= daughter()
# d.asserts()
# d.accept()
# s=son()
# s.asserts()
# s.Agree()

class grand_father:
   def liabilities(self):
     print("3000000 of liabilities")
class Father(grand_father):
  def asserts(self):
      print("My whole asserts belongs to my two children with 50% of share ")
class daughter(Father):
    def accept(self):
        print("I accepted !")
class son (Father,grand_father):
    def Agree(self):
        print("I agree!")
d= daughter()
d.asserts()
d.accept()
d.liabilities()
s=son()
s.asserts()
s.Agree()
s.liabilities()


