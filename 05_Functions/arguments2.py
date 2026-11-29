def person(name,age):
    print("name:",name)
    print("age:",age)
person('ashok',22)
#keyword arguments
person(age=22,name='ashok')
def person2(name,**xy):#** dictionary..one is for keys and another for values
    print("name:",name)
    for k,v in xy.items():#k,v =>keys and values
        print(k,":",v)  
person2(name='ashok',age=22,loc="chn",tech="python")