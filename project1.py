# Function to calculate rate per hour (amount paid per hour)
def calculateOtRate():
  if currentMonth.lower() in month1:
    otRate = float((bSalary / 31)/8)
  elif currentMonth.lower() in month2:
    otRate = float((bSalary / 30)/8)
  else:
    otRate = float((bSalary / 28)/8)
  return otRate

# Function to calculate net salary after detection and over time 
def OTCalculator(currentmonth , bSalary,otRate):
  otRate = calculateOtRate()
  netsalary = bSalary + (otRate * ((otHours - detectedHours) * 2))
  return netsalary


month1 = ["january" , "march" , "may" , "july" , "august" , "october" , "december"]
month2 = ["april" , "june" , "september" , "november"]
month3 = "february"
netsalry = 0
otRate = 0

bSalary = float(input("Enter your Basic Salary: "))
otHours = float(int(input("Enter your Over Time (OT) in minutes: "))/60)
detectedHours = float(int(input("Enter your Detected time in minutes: "))/60)
currentMonth = input("Enter your current month: ")

netSalary = OTCalculator(currentMonth,bSalary,otRate)
print(f"Your net salary is including your over time is : {netSalary}")  