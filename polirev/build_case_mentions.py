import re,csv,pymupdf
pdf=pymupdf.open('reviewer.pdf')
regex=re.compile(r'\b(?:[A-Z][A-Za-zÀ-ÖØ-öø-ÿ\u2019\-]+(?:\s+(?:[A-Z][A-Za-zÀ-ÖØ-öø-ÿ\u2019\-]+|of|the|de|and|Inc\.?|Jr\.?)){0,5})\s+v\.\s+(?:[A-Z][A-Za-zÀ-ÖØ-öø-ÿ\u2019\-]+(?:\s+(?:[A-Z][A-Za-zÀ-ÖØ-öø-ÿ\u2019\-]+|of|the|de|and|Inc\.?|Jr\.?)){0,5})')
rows=[]
for p in range(4,261):
 text=' '.join(pdf[p-1].get_text(sort=True).split())
 for m in regex.finditer(text):rows.append((p,m.group(),text[max(0,m.start()-60):min(len(text),m.end()+100)]))
with open('case-mentions-extraction.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['PDF page','Possible case-name excerpt (unverified)','Surrounding extracted text']);w.writerows(rows)
print(len(rows),'possible inline mentions; not a count of cases')
