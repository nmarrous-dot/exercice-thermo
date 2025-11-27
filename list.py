import numpy as np
B0=-0.0001503
B1=-0.0002130
B2=252.5
R=8.314
p=int(imput("donner p"))
p1=p*101325  
T=[250,300,350,400,450,500]
for i in T
b=B0+B1*(np.exp(-B2/Ti))
z=1+(b*p1)/(R*Ti)
print(b,z)
