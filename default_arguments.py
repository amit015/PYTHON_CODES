def calculate_marks(eng, hin, maths, physics, chem, biology, history = 0):
    print(f"eng: {eng}")
    print(f"hin: {hin}")
    print(f"maths: {maths}")
    print(f"physics: {physics}")
    print(f"chem: {chem}")
    print(f"biology: {biology}")
    print(f"history: {history}")

calculate_marks(60,78,98,34,45,67,56)
calculate_marks(60,78,98,34,45,45)

# positional arguments
calculate_marks(eng=11,hin=13,maths=99,physics=34,biology=98,history=67,chem=76)
calculate_marks(eng=11,hin=13,maths=99,physics=34,biology=98,chem=76)



