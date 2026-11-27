myTuple = []

myTuple.append(("Kecy", 18, 2006))
myTuple.append(("Dio", 31, 1991))
myTuple.append(("Te", 18, 1542))
myTuple.append(("Ti", 10, 1621))
myTuple.append(("Lu", 12, 1234))
myTuple.append(("HU", 53, 5161))
myTuple.append(("ERT", 35, 2711))
myTuple.append(("BDE", 32, 7124))

#for tuple in myTuple:
#    print(tuple)

lineCounter = 0
for lineCounter, person in enumerate(myTuple):
  print(lineCounter, person)