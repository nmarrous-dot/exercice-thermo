import numpy as np
p=int(imput("donner p"))
T=int(imput("donner T"))
B0=-0.0001503
B1=-0.0002130
B2=252.5
B=B0+B1*(np.exp(-B2/T))
R=8.314
p1=p*101325
z=1+(B*p1)/(R*T)
print(z,B)
