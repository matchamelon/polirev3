import csv,json,re,pymupdf,collections
pdf=pymupdf.open('reviewer.pdf')
rows=[r for r in csv.DictReader(open('inventory.csv',encoding='utf-8-sig')) if 'Memorize' in r['Candidate categories'].split('; ')]
by_page=collections.defaultdict(list)
for r in rows: by_page[int(r['PDF page'])].append(r)
parts=[(4,21),(22,42),(43,62),(63,84),(85,109),(110,133),(134,156),(157,179),(180,203),(204,234),(235,260)]
passages={}; current=None;curpart=None
for p in range(4,261):
 part=next(i for i,(lo,hi) in enumerate(parts) if lo<=p<=hi)
 if part!=curpart: current=None;curpart=part
 text=pdf[p-1].get_text(sort=True)
 lines=[re.sub(r'\s+$','',x).strip() for x in text.splitlines()]
 lines=[x for x in lines if x and x!='POLIREV Reviewer | Post-Midterm' and x!=str(p)]
 markers=[i for i,x in enumerate(lines) if re.match(r'^MEMORIZE\b',x,re.I)]
 expected=by_page[p]
 if len(markers)!=len(expected):raise Exception((p,len(markers),len(expected)))
 mi=0
 for line in lines:
  if re.match(r'^MEMORIZE\b',line,re.I):
   row=expected[mi];mi+=1;current=row['ID'];passages[current]=[]
  if current is not None:
   if not passages[current] or passages[current][-1]['p']!=p:passages[current].append({'p':p,'text':''})
   passages[current][-1]['text']+=line+'\n'
for v in passages.values():
 for z in v:z['text']=z['text'].strip()
assert len(passages)==len(rows)==378
with open('memorize-data.js','w',encoding='utf8') as f:f.write('const memorizePassages='+json.dumps(passages,ensure_ascii=False,separators=(',',':'))+';\n')
with open('memorize-coverage.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['Marker ID','Part','Marker PDF page','Source pages in passage','Marker excerpt','Related cards (1-based in part)','Coverage basis'])
 for r in rows:w.writerow([r['ID'],r['Part'],r['PDF page'],', '.join(str(z['p']) for z in passages[r['ID']]),r['Source excerpt'],r['Related card numbers in the same part'],'Extracted full source passage until next marker or end of part; card links are related, not an exhaustive manual verification'])
print('passages',len(passages),'maxpages',max(len(x) for x in passages.values()),'max chars',max(sum(len(z['text']) for z in x) for x in passages.values()))
