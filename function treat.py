print("Welcome to the Data Analyzer and Transformer Program")
Data = []
while True :
   print("\nMain Menu")
   print("1.Input Data ")
   print("2.Display Data summary (Built-in functions )")
   print("3.Calculate Factorial(Recusion)")
   print("4.Filter Data by Threshold(Lamda Function)")
   print("5.Sort Data")
   print("6.Display Dataset Statics(Return Multiple Values)")
   print("7.Exit program")

   choice = int(input("Please enter the choice : "))
   
   if choice == 1:
       Data =list(map(int,input("enter the data for a 1D array (separated by spaces): ").split()))
       print(Data)
       print("Data has been stored succesfully")

   elif choice == 2:
       print("Data Summary:")
       print("Total elements: ",len( Data))
       print("minimum value: ",min(Data))
       print("maximum value: ",max(Data))
       print("sum of all number: ",sum(Data))
       print("Average :",round(sum(Data)/len(Data)))
   elif choice == 3:
         def factorial(n):
            if n == 0 or n == 1:
               return 1
            return n*factorial(n-1)
         print(factorial(5))
   elif choice == 4:
      thresold = int(input("Enter a thresold value to filter out data above this value: "))
      filtered = list(filter(lambda x : x >= thresold,Data))
      print(f"/nfiltered data(values>= {thresold}")
      print(','.join(map(str , filtered)))

   elif choice == 5:
      print("choose sorting option:")
      print("1.Ascending order")
      print("2.Decending order")
      choose = int(input("Enter the choose: "))
      if choose == 1:
          print("sorted data in ascending order:")
          print(','.join(map(str,sorted(Data))))
      else: 
        print("sorted data in decending order: ")
        print(','.join(map(str,sorted(Data,reverse = True))))
   elif choice == 6:
      print("dataset statistics:")
      def dataset_statistic(arr):
          mini = min(arr)
          maxi = max(arr)
          total = sum(arr)
          Average = round(sum(Data)/len(Data))
          return mini,maxi,total,Average
      maxi,mini,total,Average = dataset_statistic(Data)
      print(mini)
      print(maxi)
      print(total)
      print(Average)
         
   elif choice == 7:
       print("Thankyou for using Data Analyzer\nand Transformer Program. Good bye!")
       break
else:
    print("invalid option,please try between 1 to 7")
