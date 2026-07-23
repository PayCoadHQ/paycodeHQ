# calculate discount
a = float(input())
if a>=5000:  d=a*0.2
elif a>=3000:  d=a*0.15
elif a>=1000: d=a*0.1
else: d=0
print(a-d)