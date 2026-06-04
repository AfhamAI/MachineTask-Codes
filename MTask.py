'''
li = [1, 3, 2, 1, 4, 1, 3]
freq = {}
HighestValue = 0
HighestKey = None

for i in li: 
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

for key, value in freq.items():
    if value > HighestValue:
        HighestValue = value
        HighestKey = key
    
for i in li:
    if freq[i] == HighestValue:
        print(i)
        break

    '''

#----------------------------------------------------------

"""
Largest = 0

li = [5, 12, 3, 8, 7]
evenLi = []

for i in li:
    if i%2 == 0:
        evenLi.append(i)

for i in evenLi:
    if i > Largest:
        Largest = i

print(Largest)"""



#----------------------------------------------------------
"""
text = input("Enter Your Word: ")
text = text.lower()
rev = text[::-1]

if rev == text:
    print("Palindrone")
else:
    print("Not Palindrone")"""




#----------------------------------------------------------

"""
text = "Data science is interesting"
textLi = text.split()
print(len(textLi))
"""


#----------------------------------------------------------

"""li =  [3, 1, 4, 4, 2, 5]
dupe={}

for i in li:
    if i in dupe:
        dupe[i] += 1
    else:
        dupe[i] = 1

for i in li:
    if dupe[i] > 1:
        print(i)
        break
"""
