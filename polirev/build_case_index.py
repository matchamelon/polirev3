import csv,json,re,unicodedata
q=json.loads(open('case-practice-data.js',encoding='utf8').read()[len('const casePractice='):-2])
rows=[r for r in csv.DictReader(open('inventory.csv',encoding='utf-8-sig')) if 'Case' in r['Candidate categories'].split('; ')]
def norm(x):
 x=unicodedata.normalize('NFKD',x.upper());x=''.join(c for c in x if not unicodedata.combining(c));return re.sub(r'[^A-Z0-9]+',' ',x).strip()
def plaintiff(name):
 x=norm(name);x=re.sub(r'^CASES? ', '', x);return x.split(' V ')[0].strip()
alias={'p9b15':['DOH V'],'p26b6':['BANGKO SENTRAL CASE'],'p151b4':['CSC V ANDAL'],'p213b18':['IN RE VELOSO'],'p17b13':['GTZ'],'p64b4':['ONG'],'p64b12':['ONG'],'p73b2':['ABAKADA'],'p150b13':['MACEDA'],'p172b19':['OSMENA'],'p184b3':['ISAAA'],'p231b3':['CENTRAL BANK']}
# Manually checked heading-to-question corrections. These fix known false
# positives and multi-case headings, but do not assert exhaustive coverage.
verified={
'p29b12':['case-019'], 'p29b15':['case-177'],
'p33b8':['case-021','case-277'], 'p54b13':['case-279'],
'p73b2':['case-046','case-225'],
'p151b4':['case-101','case-200'], 'p160b15':['case-105','case-106'],
'p163b5':['case-107','case-108','case-207'],
'p172b19':['case-113','case-226'], 'p252b12':['case-165','case-289'],
'p256b14':['case-167','case-290'],
}
with open('case-coverage.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['Inventory ID','Part','PDF page','Reviewer case heading (extract)','Related practice question IDs','Mapping note'])
 for row in rows:
  n=plaintiff(row['Source excerpt']);matches=[]
  for c in q:
   if abs(int(row['PDF page'])-c['page'])>1:continue
   if int(row['Part'])!=c['part']:continue
   a=plaintiff(c['name']);
   if (len(a)>=3 and (a in n or n in a)) or any(aliasword in norm(c['name']) for aliasword in alias.get(row['ID'],[])):
    matches.append(c['id'])
  if row['ID'] in verified:
   matches=verified[row['ID']]; note='Manually corrected relationship for this heading; does not establish exhaustive coverage.'
  else:
   note='Automatic approximate relation only; a heading may name several cases. Empty means no near-page match, not proof of no question. Does not inventory all case mentions.'
  w.writerow([row['ID'],row['Part'],row['PDF page'],row['Source excerpt'],', '.join(matches),note])
with open('case-question-index.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['Question ID','Part','PDF page','Case basis','Scenario','Question type']);
 for c in q:w.writerow([c['id'],c['part'],c['page'],c['name'],c['q'],'Reviewer note (objective)' if c.get('kind')=='source-note' else 'Case scenario'])
print('case heading blocks',len(rows),'questions',len(q))
