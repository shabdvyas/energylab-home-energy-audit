APPLIANCES=[("AC 1.5 ton",1500,8,0.7),("Fridge",150,24,0.45),("Geyser",2000,1,1.0),("Ceiling fans x4",280,14,1.0),("TV",110,6,1.0),("Washing machine",500,1,0.8),("LED lights",120,7,1.0),("Water pump",750,1,1.0)]
def bill(kwh):
    slabs=[(100,3.0),(200,4.5),(300,6.0),(float("inf"),7.5)]; cost=prev=0
    for limit,rate in slabs:
        use=max(0,min(kwh,limit)-prev); cost+=use*rate; prev=limit
    return cost
def main():
    rows=[]
    for name,w,hours,duty in APPLIANCES:
        kwh=w*hours*duty*30/1000; rows.append((kwh,name))
    rows.sort(reverse=True); total=sum(k for k,_ in rows)
    for kwh,name in rows:
        print(f"{name:18s} {kwh:7.1f} kWh/month  ({kwh/total*100:.1f}% of home)")
    print(f"Total {total:.1f} kWh/month -> slab bill Rs {bill(total):.0f}")
    print(f"If AC set 24C instead of 18C (-25% AC energy): save Rs {bill(total)-bill(total-rows[0][0]*0.25):.0f}/month")
if __name__=="__main__": main()
