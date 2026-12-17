import math
# phreeqc.dat (USGS master) 25 C
logKsp=-8.45; logKH=-1.468; logK1=16.681-10.329; logK2=10.329; logKw=-14.0
logK2=-10.329; logK1=-6.352
Ksp=10**logKsp;KH=10**logKH;K1=10**logK1;K2=10**logK2;Kw=1e-14
A=0.5085 # Debye-Huckel A at 25C (Davies)
def lg(z,I):
    s=math.sqrt(I); return 10**(-A*z*z*(s/(1+s)-0.3*I))
def solve(pco2,davies):
    # unknowns: Ca (m). CO2aq = KH*pCO2 ; H via charge balance
    co2=KH*pco2
    g1=g2=gH=gOH=gca=1.0; I=0
    for _ in range(200):
        # activity H solve: 2Ca + H = HCO3 + 2CO3 + OH ; Ca from Ksp
        def f(pH):
            aH=10**-pH
            aHCO3=K1*co2/aH; aCO3=K2*aHCO3/aH
            HCO3=aHCO3/g1; CO3=aCO3/g2; Ca=Ksp/(aCO3*gca)*1.0/ (1) # aCa=Ksp/aCO3 => Ca=aCa/gca
            Ca=(Ksp/aCO3)/gca
            H=aH/gH; OH=Kw/aH/gOH
            return 2*Ca+H-HCO3-2*CO3-OH, Ca,HCO3,CO3,H,OH
        lo,hi=4.0,12.0
        for _ in range(80):
            mid=(lo+hi)/2
            if f(mid)[0]>0: lo=mid
            else: hi=mid
        pH=(lo+hi)/2; r=f(pH)
        Ca,HCO3,CO3,H,OH=r[1:]
        if not davies: break
        I=0.5*(4*Ca+HCO3+4*CO3+H+OH)
        n=(lg(1,I),lg(2,I),lg(1,I),lg(1,I),lg(2,I))
        if abs(n[0]-g1)<1e-10: break
        g1,g2,gH,gOH,gca=n[0],n[1],n[2],n[3],n[4]
    return pH,Ca,HCO3,I
for lab,p in [("10^-3.5",10**-3.5),("420 ppm",4.2e-4),("10^-2",1e-2),("5% (cam. carb.)",0.05),("1 atm",1.0)]:
    for d in (False,True):
        pH,Ca,HCO3,I=solve(p,d)
        print(f"{lab:16s} davies={d!s:5s} pH={pH:.3f} Ca={Ca*1e3:.4f} mmol/L ({Ca*40078:.2f} mg/L) HCO3={HCO3*1e3:.4f} mmol/L I={I:.5f}")
