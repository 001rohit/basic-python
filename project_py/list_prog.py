mylist=[]

def addData():
    val = int(input("enter value: "))
    for i in range(0,val):
        EnterData = input("Enter color name: ") 
        mylist.append(EnterData)
    
def showData():
    print(mylist)

def clearData():
     mylist.clear()
def removeData():
    enterIndexNum = int(input("enter no. :"))
    mylist.remove(enterIndexNum)

runProg = 6

while runProg>=6:
    print("1. Add Data in List")
    print("2. Show Data in List ")
    print("3. Clear all data in List")
    print("4. Remove Data in List")
    print("5. Clear all data in List")
    print("6.Exit program")

    enterNum = int(input("Enter your choice: "))

    if enterNum==1:
        addData()
    elif enterNum==2:
        showData()
    elif enterNum==3:
        removeData()
    elif enterNum==3:
        removeData()
    elif enterNum==3:
        removeData()
    elif enterNum==6:
        break
