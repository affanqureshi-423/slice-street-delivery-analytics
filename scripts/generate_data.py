"""Generate synthetic data for the fictional 'Slice Street Pizza' (Eltham, Woolwich, Bexleyheath).
All data is made up. Run:  python scripts/generate_data.py   (from the project root)"""
import csv, json, random, os, datetime as dt
random.seed(2026)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = f"{ROOT}/raw_data"; INC = f"{ROOT}/raw_data_incremental"
os.makedirs(RAW, exist_ok=True); os.makedirs(INC, exist_ok=True)

def W(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

stores = [("ST001","Slice Street Eltham","Eltham","SE9","2019-03-15"),
          ("ST002","Slice Street Woolwich","Woolwich","SE18","2020-07-01"),
          ("ST003","Slice Street Bexleyheath","Bexleyheath","DA6","2021-10-11")]
W(f"{RAW}/stores.csv", ["store_id","store_name","area","postcode_district","opened_date"], stores)
districts = {"ST001":[("SE9",0),("SE12",3),("SE3",5),("SE18",4),("SE7",6)],
             "ST002":[("SE18",0),("SE2",5),("SE7",3),("SE28",6)],
             "ST003":[("DA6",0),("DA7",3),("DA16",5),("DA17",7)]}
store_w = {"ST001":110,"ST002":70,"ST003":60}

# menu: (name, category, size, price GBP incl. VAT, veg, gluten, dairy)
M = []
pizzas = [("Margherita",9.99,13.99,"Y"),("Pepperoni Feast",11.99,15.99,"N"),("BBQ Chicken",11.99,15.99,"N"),
          ("Veggie Garden",10.99,14.99,"Y"),("Meat Overload",12.99,16.99,"N"),("Hot and Spicy",11.99,15.99,"N"),
          ("Hawaiian",10.99,14.99,"N"),("Vegan Supreme",11.99,15.99,"Y")]
for n,m,l,v in pizzas:
    M.append((f"{n} Medium","Pizza","Medium",m,v,"Y","N" if n=="Vegan Supreme" else "Y"))
    M.append((f"{n} Large","Pizza","Large",l,v,"Y","N" if n=="Vegan Supreme" else "Y"))
others = [("Garlic Bread","Sides",3.99,"Y","Y","Y"),("Cheesy Garlic Bread","Sides",4.99,"Y","Y","Y"),
 ("Chicken Wings 6pc","Sides",5.99,"N","N","N"),("Potato Wedges","Sides",3.99,"Y","N","N"),("Coleslaw","Sides",1.99,"Y","N","Y"),
 ("Chocolate Fudge Cake","Desserts",4.49,"Y","Y","Y"),("Cookie Dough","Desserts",3.99,"Y","Y","Y"),
 ("Cola 1.5L","Drinks",3.29,"Y","N","N"),("Lemonade 1.5L","Drinks",3.29,"Y","N","N"),("Still Water 500ml","Drinks",1.29,"Y","N","N"),
 ("Garlic and Herb Dip","Dips",0.79,"Y","N","Y"),("BBQ Dip","Dips",0.79,"Y","N","N")]
for n,c,p,v,g,d in others: M.append((n,c,"Standard",p,v,g,d))
items = [[f"I{i:03d}",*m] for i,m in enumerate(M,1)]
W(f"{RAW}/menu_items.csv", ["item_id","item_name","category","size","price_gbp","is_vegetarian","contains_gluten","contains_dairy"], items)
price = {i[0]:i[4] for i in items}
cat_w = {"Pizza":10,"Sides":3,"Desserts":1.2,"Drinks":3,"Dips":2}
item_w = [cat_w[i[2]] for i in items]; item_ids = [i[0] for i in items]

fn = ["Oliver","George","Harry","Jack","Noah","Leo","Arthur","Muhammad","Oscar","Charlie","Olivia","Amelia","Isla","Ava","Emily","Sophia","Grace","Mia","Ella","Lily","Chinedu","Priya","Ahmed","Fatima","Tomasz"]
ln = ["Smith","Jones","Taylor","Brown","Williams","Wilson","Johnson","Davies","Patel","Khan","Evans","Thomas","Roberts","Walker","Wright","Okafor","Singh","Nowak","Hughes","Clarke"]
alld = []
for s in districts: alld += [d for d,_ in districts[s]]
cust = []
for i in range(1, 2501):
    f, l = random.choice(fn), random.choice(ln)
    cust.append([f"C{i:05d}", f, l, "07700 900"+f"{random.randint(0,999):03d}", f"{f.lower()}.{l.lower()}{i}@example.com",
                 random.choice(alld), (dt.date(2022,1,1)+dt.timedelta(days=random.randint(0,1420))).isoformat(), random.choice(["Y","N"])])
for r in random.sample(cust, 50): r[5] = ""
W(f"{RAW}/customers.csv", ["customer_id","first_name","last_name","mobile","email","postcode_district","signup_date","marketing_opt_in"], cust)

drv, drivers = [], {}
dn = ["Sam","Dan","Raj","Kuba","Lewis","Ali","Femi","Josh","Ryan","Zain","Callum","Mo","Ben","Tariq","Andre","Luke","Kofi","Matt","Imran","Paul","Jamal","Nick","Aaron","Will"]
k = 0
for s in districts:
    drivers[s] = []
    for j in range(8):
        did = f"D{k+1:03d}"; drivers[s].append(did)
        drv.append([did, dn[k], random.choice(["Scooter","Scooter","Car","E-bike"]), (dt.date(2023,1,1)+dt.timedelta(days=random.randint(0,1100))).isoformat(), s]); k += 1
W(f"{RAW}/drivers.csv", ["driver_id","driver_name","vehicle_type","start_date","store_id"], drv)
slow = {drivers[s][0] for s in drivers}  # first driver of each store is slower (an insight for your dashboard)

promos = [("STUDENT15","15% off for students","PERCENT",15,"2026-01-01","2026-12-31"),
          ("FAMILY5","5 GBP off orders over 25 GBP","FIXED",5,"2026-01-01","2026-12-31"),
          ("MIDWEEK25","25% off on Tuesday and Wednesday","PERCENT",25,"2026-01-01","2026-12-31"),
          ("WELCOME10","10% off your first order","PERCENT",10,"2026-01-01","2026-12-31")]
W(f"{RAW}/promo_codes.csv", ["promo_code","description","discount_type","value","valid_from","valid_to"], promos)

dow_f = {0:.8,1:.8,2:.85,3:.95,4:1.35,5:1.4,6:1.15}
hours = list(range(11,24)); hw = [2,5,6,4,3,4,8,12,13,11,7,4,1]

def gen(days):
    O, L, C = [], [], []
    for d in days:
        sp = 1.5 if (d.month==10 and d.day==31) else 1.6 if (d.month==11 and d.day==5) else 1.0
        for s in districts:
            n = round(store_w[s]*dow_f[d.weekday()]*sp*random.uniform(.9,1.1))
            for q in range(1, n+1):
                oid = f"SS-{d:%Y%m%d}-{s}-{q:04d}"
                h = random.choices(hours, hw)[0]
                odt = dt.datetime(d.year,d.month,d.day,h,random.randint(0,59),random.randint(0,59))
                typ = random.choices(["Delivery","Collection"],[70,30])[0]
                ch = random.choices(["App","Website","Just Eat","Uber Eats","Phone"],[38,22,20,14,6])[0] if typ=="Delivery" \
                     else random.choices(["App","Website","In-Store","Phone"],[35,25,30,10])[0]
                cid = "" if random.random()<.06 else f"C{random.randint(1,2500):05d}"
                lines = []
                for ln_no in range(1, random.choices([1,2,3,4,5],[20,35,25,12,8])[0]+1):
                    it = random.choices(item_ids, item_w)[0]
                    lines.append([oid, ln_no, it, random.choice([1,1,1,2]), price[it]])
                sub = sum(x[3]*x[4] for x in lines)
                promo, disc = "", 0.0
                if random.random() < .18:
                    p = random.choice(promos)[0]
                    if p=="MIDWEEK25" and d.weekday() not in (1,2): p="STUDENT15"
                    if p=="FAMILY5" and sub<25: p="STUDENT15"
                    promo = p
                    disc = round(sub*{"STUDENT15":.15,"MIDWEEK25":.25,"WELCOME10":.10}[p],2) if p!="FAMILY5" else 5.0
                fee = 2.49 if (typ=="Delivery" and ch in ("App","Website","Phone") and sub<20) else 0.0
                tip = random.choice([1,1.5,2,3,4]) if (typ=="Delivery" and random.random()<.30) else 0.0
                pay = "Platform payment" if ch in ("Just Eat","Uber Eats") else random.choices(["Card","Apple Pay","Google Pay","PayPal","Cash"],[55,18,10,7,10])[0]
                if typ=="Delivery" and pay=="Cash": pay = "Card"
                drv_id = dist = ""; disp = deliv = ""
                status = ""
                if typ=="Delivery":
                    dist, extra = random.choice(districts[s]); drv_id = random.choice(drivers[s])
                    if random.random() < .05: status = "Cancelled"
                    else:
                        status = "Delivered"
                        peak = 3 if h in (18,19,20) else 0
                        prep = random.randint(7,12)+peak+(2 if d.weekday() in (4,5) else 0)
                        trav = max(4, round(8+extra*.6+random.gauss(4,3)+(6 if drv_id in slow else 0)))
                        dsp = odt+dt.timedelta(minutes=prep, seconds=random.randint(0,59)); dlv = dsp+dt.timedelta(minutes=trav, seconds=random.randint(0,59))
                        disp, deliv = dsp.strftime("%Y-%m-%d %H:%M:%S"), dlv.strftime("%Y-%m-%d %H:%M:%S")
                        mins = (dlv-odt).total_seconds()/60
                        if random.random() < (.16 if mins>38 else .015):
                            cat = "Late delivery" if mins>38 and random.random()<.7 else random.choice(["Missing item","Cold food","Wrong item"])
                            rt = random.choices(["Refund","Voucher","No action"],[45,35,20])[0]
                            C.append({"complaint_id":None,"order_id":oid,"created_at":(dlv+dt.timedelta(minutes=random.randint(10,180))).strftime("%Y-%m-%d %H:%M:%S"),
                                      "category":cat,"status":random.choice(["Closed","Closed","Open"]),
                                      "resolution":{"type":rt,"amount_gbp":round(random.choice([3,5,8,10,sub*.5]),2) if rt!="No action" else 0.0}})
                else:
                    status = "Cancelled" if random.random()<.03 else "Collected"
                O.append([oid, odt.strftime("%Y-%m-%d %H:%M:%S"), s, cid, ch, typ, dist, drv_id, promo, pay, status, disp, deliv, f"{disc:.2f}", f"{fee:.2f}", f"{tip:.2f}"])
                L += lines
    return O, L, C

OH = ["order_id","order_datetime","store_id","customer_id","channel","order_type","delivery_district","driver_id","promo_code","payment_method","order_status","dispatched_datetime","delivered_datetime","discount_gbp","delivery_fee_gbp","tip_gbp"]
LH = ["order_id","line_no","item_id","quantity","unit_price_gbp"]

def dirty(O, L):
    n = len(O)
    for r in random.sample(O, int(n*.02)): r[1] = dt.datetime.strptime(r[1], "%Y-%m-%d %H:%M:%S").strftime("%d/%m/%Y %H:%M")
    for r in random.sample(O, int(n*.01)): r[4] = ""
    for r in random.sample([r for r in O if r[6]], int(n*.03)): r[6] = random.choice([r[6].lower(), " "+r[6]+" "])
    for r in random.sample([r for r in O if r[8]], max(1,int(n*.005))): r[8] = r[8].lower()
    for r in random.sample([r for r in O if r[10]=="Delivered"], int(n*.01)): r[10] = random.choice(["delivered","DELIVERED"])
    for r in random.sample([r for r in O if r[12]], int(n*.01)):  # delivered before dispatched
        t = dt.datetime.strptime(r[11], "%Y-%m-%d %H:%M:%S"); r[12] = (t-dt.timedelta(minutes=5)).strftime("%Y-%m-%d %H:%M:%S")
    O += [r[:] for r in random.sample(O, int(n*.015))]; random.shuffle(O)
    m = len(L)
    for r in random.sample(L, int(m*.01)): r[3] = random.choice([0,-1])
    for r in random.sample(L, int(m*.01)): r[4] = ""
    L += [r[:] for r in random.sample(L, int(m*.015))]; random.shuffle(L)
    return O, L

def span(a, b): return [a+dt.timedelta(days=i) for i in range((b-a).days+1)]
allC = []
for tag, days, outdir in [("2026_09", span(dt.date(2026,9,1), dt.date(2026,9,30)), RAW),
                          ("2026_10", span(dt.date(2026,10,1), dt.date(2026,10,31)), RAW),
                          ("2026_11", span(dt.date(2026,11,1), dt.date(2026,11,20)), RAW),
                          ("2026_11_21_to_26", span(dt.date(2026,11,21), dt.date(2026,11,26)), INC)]:
    O, L, C = gen(days)
    if outdir == RAW: allC += C
    O, L = dirty(O, L)
    W(f"{outdir}/orders_{tag}.csv", OH, O); W(f"{outdir}/order_lines_{tag}.csv", LH, L)
    print(tag, len(O), "orders", len(L), "lines")
allC.sort(key=lambda c: c["created_at"])
for i, c in enumerate(allC, 1): c["complaint_id"] = f"CMP-{i:05d}"
json.dump(allC, open(f"{RAW}/complaints.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("complaints", len(allC))
