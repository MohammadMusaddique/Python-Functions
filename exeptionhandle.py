class msg(Exception):
    def __init__(self,m):
        super().__init__(m)
marks=[]
try:
    marks=list(map(int,input("Enter marksin 6 subjects only").split()))
    if len(marks)!=6:
        if m<0 or m>100:
            raise msg("marks should be betn 0 to 100")
except msg as e:
    print("Error Occured",e)
else:
    print("No Error")
