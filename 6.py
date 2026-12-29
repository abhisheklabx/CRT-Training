def func(value, values):
    var=1
    values[0]=44

t=3
v=[1,2,3]

func(t,v)
print(t,v[0])

#v value changes to 44 at index 0 but t value remains same as 3 because it is passed by value and print as it is