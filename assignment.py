import json
from math import ceil

def parse_line(line):
    line=line.strip()
    parts=line.split(",")
    if len(parts)!=2:
        raise ValueError("expected 2 values")
    fruit=parts[0].strip().lower()
    kg_str=parts[1].strip()
    if not kg_str.isdigit():
        raise ValueError("kg must be a whole number")
    kg=int(kg_str)
    if kg<1 or kg>500:
        raise ValueError("kg must be from 1 to 500")
    return (fruit,kg)

def trucks_needed(kg):
    return ceil(kg/100)

def load_totals(filename):
    try:
        with open(filename,"r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

totals=load_totals("totals.json")
lines=[]
found=True

try:
    with open("today.csv","r") as f:
        f.readline()
        for line in f:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found=False

if found:
    accepted=0
    rejected=0
    today_kg=0
    errors=[]
    line_num=2

    for line in lines:
        if line.strip()=="":
            line_num+=1
            continue
        try:
            fruit,kg=parse_line(line)
            totals[fruit]=totals.get(fruit,0)+kg
            today_kg+=kg
            accepted+=1 
        except ValueError as error:
            rejected+=1
            errors.append(f"line {line_num}: {error}")
        line_num+=1

    with open("errors.txt","w") as f:
        for e in errors:
            f.write(e+"\n")

    with open("totals.json","w") as f:
        json.dump(totals,f,indent=2)

    with open("history.txt","a") as f:
        f.write(f"{accepted} accepted, {rejected} rejected, {today_kg} kg\n")

    print(f"Accepted deliveries: {accepted}")
    print(f"Rejected deliveries: {rejected}")
    print(f"Kilograms today: {today_kg}")
    print(f"Trucks needed: {trucks_needed(today_kg)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        top_fruit=""
        max_kg=-1
        for k,v in totals.items():
            print(f"  {k}: {v}")
            if v>max_kg:
                max_kg=v
                top_fruit=k
        print(f"Top fruit: {top_fruit} ({max_kg} kg)")
