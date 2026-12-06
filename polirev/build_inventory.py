import pymupdf,re,json,csv,collections
pdf=pymupdf.open('reviewer.pdf')
bounds=[(4,21),(22,42),(43,62),(63,84),(85,109),(110,133),(134,156),(157,179),(180,203),(204,234),(235,260)]
sections=['A. Arigo v. Swift','A. Midterm examination','A. Written quiz','A. Published rules','A. Condonation','A. Basic concepts','A. Term limits','A. Filipino First','A. Health and ecology','A. Quo warranto','A. Judicial and Bar Council']
mapping=collections.defaultdict(list)
for path,start in [('part1-map.json',13),('part2-map.json',12),('part3-map.json',10),('part4-map.json',11),('part5-map.json',13),('part6-map.json',11),('part7-map.json',11),('part8-map.json',11),('part9-map.json',11),('part10-map.json',12),('part11-map.json',13)]:
 with open(path,encoding='utf8') as f:
  for n,card in enumerate(json.load(f),start=start):
   for item_id in card['ids']: mapping[item_id].append(n)
items=[];pages=[]; per=collections.Counter(); catcount=collections.Counter(); current=-1; section=''
for pn in range(4,261):
 part=next(i for i,(a,b) in enumerate(bounds) if a<=pn<=b)
 if current!=part: current=part;section=sections[part]
 blocks=[]
 for b in pdf[pn-1].get_text('blocks'):
  if len(b)<5:continue
  t=re.sub(r'\s+',' ',b[4]).strip()
  if not t or t.startswith('POLIREV Reviewer') or t==str(pn):continue
  blocks.append(t)
 pages.append({'p':pn,'d':part,'text':'\n\n'.join(blocks)})
 for j,t in enumerate(blocks):
  if re.match(r'^[A-I]\. [\"“]?[A-Z]',t) and len(t)<180 and not re.match(r'^[A-I]\. (Only|The question)',t):section=t
  cats=[]
  if re.match(r'^MEMORIZE\b',t,re.I):cats.append('Memorize')
  if re.match(r'^CASES?:',t,re.I):cats.append('Case')
  if re.match(r'^(BAR FLAG|FINAL EXAM FLAG|ON THE FINAL EXAM)',t,re.I) or re.search(r'\bBAR FLAG\b',t,re.I):cats.append('Exam flag')
  if re.match(r'^(NOTE|CORRECTION|HIS VIEW|HIS SUBMISSION|AN OPEN POINT)',t,re.I):cats.append('Note / opinion')
  if re.search(r'\b(?:within|not later than|before|after|period|deadline|expires?|expiration|days?|months?|years?|adjournment)\b',t,re.I) and re.search(r'\b(?:\d+|one|two|three|four|five|six|seven|ten|fifteen|thirty|sixty|ninety|next|full|same)\b',t,re.I):cats.append('Deadline / period')
  if re.search(r'\b(?:except|exception|unless|subject to|but not|does not apply)\b',t,re.I):cats.append('Exception')
  if re.match(r'^(?:\d+[.)]|\([0-9]+\))\s',t):cats.append('Numbered item')
  if re.search(r'\b(?:THE RULE|THE DOCTRINE|THE REQUISITES|HELD\.|CONST\. art\.|the Constitution (?:provides|requires)|the Court held)\b',t,re.I):cats.append('Rule / holding')
  if not cats:continue
  item_id=f'p{pn}b{j+1}'
  refs=mapping.get(item_id,[])
  obj={'id':item_id,'p':pn,'d':part,'section':section,'cats':cats,'text':t,'status':'Partially linked' if refs else 'Unmapped','cards':refs}
  items.append(obj);per[part]+=1;catcount.update(cats)
with open('inventory-data.js','w') as f:f.write('const inventory='+json.dumps(items,ensure_ascii=False,separators=(',',':'))+';\nconst pageTexts='+json.dumps(pages,ensure_ascii=False,separators=(',',':'))+';\n')
with open('inventory.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['ID','Part','PDF page','Section','Candidate categories','Source excerpt','Mapping status','Related card numbers in the same part']);
 for x in items:w.writerow([x['id'],x['d']+1,x['p'],x['section'],'; '.join(x['cats']),x['text'],x['status'],', '.join(str(n) for n in x['cards'])])
with open('inventory-summary.json','w') as f:json.dump({'candidates':len(items),'pages':len(pages),'by_part':dict(per),'categories':dict(catcount)},f,indent=2)
print('pages',len(pages),'candidates',len(items),'parts',per,'tags',catcount)
