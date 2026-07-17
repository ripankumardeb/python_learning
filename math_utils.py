def add(x,y):
    return x+y

def sub(x,y):
    return x-y

def mul(x,y):
    return x*y

def div(x,y):
    if(y==0):
        raise ValueError("cannot divide by zero")
    return x/y

def hello():
    print("hello print hoya")

if __name__ == "__main__":
    print("after main i write")
    hello()