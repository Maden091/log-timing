import re,sys
from decimal import*
print(f"{sum(map(Decimal,re.findall(r'\btook\s*=\s*(\d*\.?\d+)\s*ms\b',sys.stdin.read())),Decimal(0)).normalize():f}")
