# Net Worth Tracker India
def inr(amount):
    sign="-" if amount<0 else "";s=str(int(abs(round(amount))))
    if len(s)<=3:return sign+"Rs "+s
    head,tail=s[:-3],s[-3:];parts=[]
    while len(head)>2:parts.insert(0,head[-2:]);head=head[:-2]
    if head:parts.insert(0,head)
    return sign+"Rs "+",".join(parts+[tail])
class NetWorth:
    def __init__(self):self.assets={};self.liabilities={}
    def add_asset(self,name,amount,liquid=False):self.assets[name]=(amount,liquid)
    def add_liability(self,name,amount):self.liabilities[name]=amount
    def total_assets(self):return sum(v for v,_ in self.assets.values())
    def total_liabilities(self):return sum(self.liabilities.values())
    def net_worth(self):return self.total_assets()-self.total_liabilities()
    def liquid_ratio(self):
        liquid=sum(v for v,is_liquid in self.assets.values() if is_liquid)
        return liquid/self.total_assets() if self.total_assets() else 0
    def debt_ratio(self):
        return self.total_liabilities()/self.total_assets() if self.total_assets() else 0
    def project(self,years,asset_growth=0.10,liability_paydown=0.15):
        a,l=self.total_assets(),self.total_liabilities();out=[]
        for y in range(1,years+1):
            a*=1+asset_growth;l*=1-liability_paydown;out.append((y,a-l))
        return out
if __name__=="__main__":
    nw=NetWorth()
    nw.add_asset("Savings account",150000,True);nw.add_asset("PPF",420000)
    nw.add_asset("Mutual funds",650000);nw.add_asset("Gold",180000)
    nw.add_liability("Home loan",900000);nw.add_liability("Credit card",25000)
    print("Assets:",inr(nw.total_assets()));print("Liabilities:",inr(nw.total_liabilities()))
    print("Net worth:",inr(nw.net_worth()))
    print(f"Liquid ratio: {nw.liquid_ratio():.1%}  Debt ratio: {nw.debt_ratio():.1%}")
    for y,val in nw.project(5):print(f"Year {y}: {inr(val)}")
