amount=int(input("Enter amount to withdraw: "))

Note1=amount//100
note2=(amount%100)//50
Note3=((amount%100)%50)//10

print("Notes of 100 pounds=",Note1)
print("Notes of 50 pound=",note2)
print("Notes of 10 pound=", Note3)

