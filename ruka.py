import math
def vrh_ruke(L1,L2,t1,t2):
    t1rad=math.radians(t1)
    t2rad=math.radians(t2)
    x=L1*math.cos(t1rad)+L2*math.cos(t1rad+t2rad)
    y=L1*math.sin(t1rad)+L2*math.sin(t1rad+t2rad)
    return x,y
rezultat=vrh_ruke(1,1,0,90)
print(rezultat)