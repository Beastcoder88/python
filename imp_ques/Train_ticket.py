class train:
  def __init__(slf,name,fare,seats):
    slf.name = name
    slf.fare = fare  
    slf.seats = seats

  def getStatus(slf):
    print(f"The name of the train is {slf.name}")
    print(f"The seats available in the train are {slf.seats}")  

  def fareInfo(slf):
    print(f"The price of the ticket is: Rs {slf.fare}")
    print("-"*50)

  def bookTicket(slf):
    if(slf.seats > 0):
      print(f"CNF -- Your ticket has been booked! Your seat number is {slf.seats}")
      slf.seats = slf.seats - 1
    else:
      print("Sorry this train is full! Kindly try in tatkal")

akash = train("purshottam",1700,9)
akash.getStatus()
akash.fareInfo()
akash.bookTicket()