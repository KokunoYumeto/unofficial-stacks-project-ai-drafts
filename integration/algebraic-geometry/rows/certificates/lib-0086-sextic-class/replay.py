"""Compute the ideal class presentation with PARI, separat​ing it from the primary's analytic 269-certificate."""
import json
import time
from cypari import pari

start = time.monotonic()
pari.allocatemem(1536000000)
pari("default(realprecision,110);setrand(269)")
field = pari("bnfinit(x^6-409115375,1)")
class_data = field.bnf_get_cyc()
answer = {"polynomial":"x^6-409115375","pari_version":str(pari("version()")),"seconds":int(time.monotonic()-start),"invariant_factors":str(class_data),"class_number":int(field.bnf_get_no()),"certification":"bnfinit relation computation; unrestricted class-number proof is separate"}
assert answer["class_number"] == 1008 and list(map(int,class_data)) == [42,6,2,2]
print(json.dumps(answer,indent=2))
