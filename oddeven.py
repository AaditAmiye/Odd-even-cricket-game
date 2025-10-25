try:
   import random as r
     
   #toss
   d  = input("TOSS: even or odd")
   e  = int(input("1-6:  "))
   c = r.randint(1,6)
   
   if (e+c)%2==0:
      if d=="even":
         print('by computer',c) 
         print("you won toss......Choose ball or bat")
         f  = input("ball or bat: ")
         
      if d=="odd":
         print('by computer',c) 
         print("you loss toss")
         f = r.randint(1,2)
         
         
   else:
      if d=="even":
         print('by computer',c) 
         print("you loss toss")
         f = r.randint(1,2)
         
      if d=="odd":
         print('by computer',c) 
         print("you win toss......Choose ball or bat")
         f  = input("ball or bat:  ")
   
   
   #game 1:ball 2:batting
   i = 0
   j = 0
   if f  == "ball":
      print("You are bowling now.........")
      while True:
         g = int(input("1-6:  "))
         if g<=6 and g>0:
            h = r.randint(1,6)
            print(h,'by computer')
            if g!=h:
               i = i+h
            else:
               print("you have to score: ",i+1)
               break
         else :
            print("Number not VALID!!.....range is from 1-6")
      
      while True:
         print("You are batting now.........")
         while True:
            g = int(input("1-6:  "))
            if g<=6 and g>0:
               h = r.randint(1,6)
               print(h,'by computer')
               if g!=h:
                  j = j+g
                  if j>=i+1:
                     print("You won")
                     break
   
               else:
                  print("you loss....score:  ",j)
                  break
         

            else :
               print("Number not VALID!!.....range is from 1-6")

         break
   
   
   
   
            
   if f=="bat":
      
      print("You are batting now.........")
      while True:
         g = int(input("1-6"))
         if g<=6 and g>0:
            h = r.randint(1,6)
            print(h,'by computer')
            if g!=h:
               j = j+g
               
            else:
               print("you score: ",j)
               print("Target : ",j+1)
               break
         else :
            print("Number not VALID!!.....range is from 1-6")
      print("You are bowling now.........")
      while True:
         g = int(input("1-6"))
         if g<=6 and g>0:
            h = r.randint(1,6)
            print(h,'by computer')
            if g!=h:
               i = i+h
               if i>=j+1:
                  print("You loss")
                  break
            else:
               print("you win by:  ",j-i)
               break
         else :
               print("Number not VALID!!.....range is from 1-6")
         break

      
   
   if f==1:
      print("You are batting now.........")
      while True:
         g = int(input("1-6"))
         if g<=6 and g>0:
            h = r.randint(1,6)
            print(h,'by computer')
            if g!=h:
               j = j+g
               
            else:
               print("you score: ",j)
               print("Target : ",j+1)
               break
         else :
                  print("Number not VALID!!.....range is from 1-6")
         
      print("You are bowling now.........")
      while True:
         g = int(input("1-6"))
         if g<=6 and g>0:
            h = r.randint(1,6)
            print(h,'by computer')
            if g!=h:
               i = i+h
               if i>=j+1:
                  print("You loss")
                  break
            else:
               print("you win by:  ",j-i)
               break
            
         else :
                  print("Number not VALID!!.....range is from 1-6")
      
         
   if f==2:
      print("You are bowling now.........")
      while True:
         g = int(input("1-6"))
         if g<=6 and g>0:
            h = r.randint(1,6)
            print(h,'by computer')
            if g!=h:
               i = i+h
            else:
               print("you have to score: ",i+1)
               break
         else :
                        print("Number not VALID!!.....range is from 1-6")
         
      while True:
         print("You are batting now.........")
         while True:
            g = int(input("1-6"))
            if g<=6 and g>0:
               h = r.randint(1,6)
               print(h,'by computer')
               if g!=h:
                  j = j+g
                  if j>=i+1:
                     print("You won")
                     break
               else:
                  print("you loss....score:  ",j)
                  break
            else :
                     print("Number not VALID!!.....range is from 1-6")
         break

except ValueError:
   print("INVALID INPUT......input numbers from 1-6")

