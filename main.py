def multiplcation(FNum,SNum,Tnum):
    answer = FNum*SNum*Tnum
    return answer
result = multiplcation(64,85,9)
print(result)

def multiplcation(FNum,SNum,Tnum=1):
    answer = FNum*SNum*Tnum
    return answer
result = multiplcation(10,20)
print(result)