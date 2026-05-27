print("HI\nHELLO\nHOTTEL")
menu={'pizza':50, 'chicken puff':40, 'egg puff':30, 'chicken roll':35, 'burger':30}
print('pizza:50\nchicken puff:40\negg puff:30 \nchicken roll:35\nburger:30')
items=input("note the item:")
num=int(input("how many:"))

order_total=0
if items in menu:
  order_total+=(menu[items]*num)
  print(f'your order value:{order_total}')
  order=input("do you want anythig else (yes/no):")
  if order=='yes':
    items2=input("enter second item:")
    num2=int(input("how many:"))
    if items2 in menu:
      order_total+=(menu[items2]*num2)
      print(f'your order value:{order_total}')
      order2=input("do you want anythig else (yes/no):")
      if order2=='yes':
       items3=input("enter second item:")
       num3=int(input("how many:"))
       if items3 in menu:
         order_total+=(menu[items3]*num3)
         print(f'your order value:{order_total}')
         order4=input("do you want anythig else (yes/no):")
         if order4=='yes':
           items4=input("enter second item:")
           num4=int(input("how many:"))
           if items4 in menu:
             order_total+=(menu[items4]*num4)
             print(f'your order value:{order_total}')
             order5=input("do you want anythig else (yes/no):")
             if order5=='yes':
               items5=input("enter second item:")
               num5=int(input("how many:"))
               if items5 in menu:
                 order_total+=(menu[items5]*num5)
                 print(f'your order value:{order_total}')
               else:
                print(f'your order value:{order_total}')  
             else:
              print(f'your order value:{order_total}')
           else:
            print(f'your order value:{order_total}')     
         else:
          print(f'your order value:{order_total}')       
       else:
        print(f'your order value:{order_total}')
      else:
       print(f'your order value:{order_total}')
    else:
     print(f'your order value:{order_total}')
    

  else:
   print(f'your order value:{order_total}')
else:
 print(f'your order value:{order_total}')