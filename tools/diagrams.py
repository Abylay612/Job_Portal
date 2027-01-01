from pathlib import Path
from html import escape
def begin(h):
 global s
 s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {h}" width="1000" height="{h}"><defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#111111"/></marker></defs><rect width="100%" height="100%" fill="white"/>'''
def save(p):Path('docs/'+p+'.svg').write_text(s+'</svg>')
def add(t):
 global s
 s+=t
def text(x,y,v,size=20,anchor='middle',bold=0,color='#000000'):
 add(f'<text x="{x}" y="{y}" font-family="Arial,Liberation Sans,sans-serif" font-size="{size}" text-anchor="{anchor}" font-weight="{700 if bold else 400}" fill="{color}">{escape(v)}</text>')
def rect(x,y,w,h,color='#ffffff'):
 add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="0" fill="{color}" stroke="#222222"/>')
def line(x,y,X,Y,a=False,dash=False):
 add(f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="#111111" stroke-width="2"'+(' marker-end="url(#a)"' if a else '')+(' stroke-dasharray="7 5"' if dash else '')+'/>')
def box(x,y,head,*rows):
 rect(x,y,350,148)
 add(f'<rect x="{x}" y="{y}" width="350" height="42" fill="black"/>')
 text(x+15,y+29,head,24,'start',1,'white')
 for i,r in enumerate(rows):text(x+14,y+66+i*24,r,20,'start')
for crd in [False,True]:
 begin(610)
 if crd:
  box(10,8,'companies','_id, name, sector, createdAt')
  box(640,8,'candidates','_id, name, email, joinedAt','skills [1..12 unique strings]')
  box(10,230,'vacancies','_id, title, monthlyKzt, status','createdAt, views','company { _id, name }','location { city, mode }')
  box(640,230,'applications','_id, candidateId, vacancyId','appliedAt, stage','unique (candidateId, vacancyId)')
  box(640,452,'interviews','_id, applicationId, startsAt','minutes, channel')
  line(12,452,555,452);text(12,493,'Embedded in each vacancy',22,'start',1)
  text(12,525,'One current employer label and one location.',21,'start')
  text(12,564,'Arrows point to the referenced _id.',21,'start')
 else:
  box(10,8,'Company','Identity, name, sector','Registration date')
  box(640,8,'Candidate','Identity, name, email','Joining date, 1..12 skill labels')
  box(10,230,'Vacancy','Identity, title, monthly pay','State, creation date, views','Location (city, working mode)')
  box(640,230,'Application','Identity, submission date, stage','One submission per pair')
  box(640,452,'Interview','Identity, start time, duration','Channel')
  line(16,452,555,452);text(16,488,'Estimated pilot averages',23,'start',1)
  text(16,520,'6 vacancies per company · 25 submissions per job',20,'start')
  text(16,551,'3 applications per candidate · 20% reach an interview',20,'start')
  text(16,582,'A vacancy owns exactly one location value.',20,'start')
 for x,y,label in [(185,156,'company._id' if crd else 'publishes'),(815,156,'candidateId' if crd else 'submits'),(815,378,'applicationId' if crd else 'leads to')]:
  line(x,y+74,x,y,crd);text(x-15,y+21,'1',20,'end');text(x-15,y+66,'0..*',20,'end');text(x+12,y+43,label,20,'start')
 line(640,305,360,305,crd);text(379,294,'1');text(610,294,'0..*');text(500,335,'vacancyId' if crd else 'receives')
 save('a3/CRD' if crd else 'a3/ERD')
 if crd:save('midterm/Final_CRD')
ink='#000000'
solid='#111111'
reply='#444444'
admin='#222222'
def actor(x,y,label,color):
 add(f'<g stroke="{color}" fill="white" stroke-width="4" stroke-linecap="round"><circle cx="{x}" cy="{y-22}" r="10"/><path d="M{x} {y-12}v28m-21 -17h42m-21 17l-15 18m15 -18l15 18"/></g>')
 text(x,y+63,label,22,'middle',1,color)
def oval(x,y,label,color,bg):
 add(f'<ellipse cx="{x}" cy="{y}" rx="154" ry="26" stroke="{color}" stroke-width="1.5" fill="{bg}"/>')
 text(x,y+7,label,21,'middle',0,ink)
begin(560)
add(f'<rect x="145" y="4" width="710" height="432" fill="#ffffff" stroke="{ink}" stroke-width="2.4"/>')
text(500,34,'Job portal',23,'middle',1)
for x,cx,clr,bg,who,rows in [
 (69,328,solid,'#f6f6f6','Candidate',['1   Search vacancies','2   Track applications','4   Apply for a job','7   Count a detail view','8   Filter by salary']),
 (931,672,reply,'#f6f6f6','Recruiter',['3   Review candidates','5   Update stage','6   Book interviews','9   Publish a job','12   Check views'])]:
 for i,label in enumerate(rows):
  y=75+i*62
  add(f'<path d="M{x+(21 if x<500 else -21)} 198 L{174 if x<500 else 826} {y}" stroke="{clr}" stroke-width="2" fill="none"/>')
  oval(cx,y,label,clr,bg)
 actor(x,199,who,clr)
for x,t in [(328,'10   Delete old drafts'),(672,'11   Rename company')]:
 add(f'<path d="M{479 if x<500 else 521} 482 L{x} 395" stroke="{admin}" stroke-width="2" fill="none"/>')
 oval(x,395,t,admin,'#f6f6f6')
actor(500,483,'Administrator',admin)
save('midterm/Use_Cases')
begin(470)
add('<defs><marker id="return" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto"><path d="M1 1L9 5L1 9" stroke="#444444" stroke-width="1.4" fill="none"/></marker></defs>')
for x,t in [(108,'Candidate'),(500,'Portal service'),(892,'MongoDB')]:
 add(f'<rect x="{x-104}" y="8" width="208" height="54" rx="0" fill="{ink}"/>')
 text(x,43,t,24,'middle',1,'white')
 add(f'<path d="M{x} 62V462" stroke="#888888" stroke-dasharray="8 6" stroke-width="2"/>')
for x,y,h in [(500,144,282),(892,260,78)]:
 add(f'<rect x="{x-8}" y="{y}" width="16" height="{h}" stroke="{solid}" stroke-width="2" fill="#dedede"/>')
for x,X,y,t,sub in [(108,492,144,'1   Search in Astana','Open hybrid or remote roles'),(508,884,260,'2   vacancies.find(…)','Project title, employer and pay'),(884,508,338,'3   Return up to two cards',''),(492,108,426,'4   Show newest matches','')]:
 c=solid if X>x else reply
 add(f'<path d="M{x} {y} H{X}" stroke="{c}" stroke-width="3" fill="none" '+('marker-end="url(#a)"' if X>x else 'marker-end="url(#return)" stroke-dasharray="9 6"')+'/>')
 text((x+X)/2,y-(72 if y==260 else 42 if sub else 17),t,23,'middle',1,c)
 if sub:text((x+X)/2,y-(44 if y==260 else 13),sub,21)
 if y==260:text(696,244,'createdAt ↓, _id ↓  ·  limit(2)',21)
save('midterm/Sequence')
