// Deterministic recruitment cohort. All dates UTC. All names fictional.
// A round is one appointment. Distinct applicationId values measure interview reach.
// The 24% second-round probability and 9% rejected-case history are simulation inputs.
const fs = require("node:fs");
process.chdir(__dirname);
let seed = 2217;
function rnd(){ seed=(Math.imul(1664525,seed)+1013904223)>>>0; return seed/4294967296; }
const pick = a=>a[Math.floor(rnd()*a.length)];
const oid = (kind,i)=>({$oid:kind+String(i).padStart(23,"0")});
const date = days=>({$date:new Date(Date.UTC(2026,0,1)+Math.floor(days*1440)*60000).toISOString()});
const rows = (n,f)=>Array.from({length:n},(_,i)=>f(i+1));
const companies=rows(24,i=>({_id:oid("1",i),
  name:["Steppe","Altai","Aral","Ishim","Saryarka","Caspian"][Math.floor((i-1)/4)]+" "+
    ["Systems","Ledger","Freight","Learning"][(i-1)%4],
  sector:["Software","Finance","Logistics","Education"][(i-1)%4],createdAt:date(-rnd()*420)}));
const roles=[["Data Analyst","SQL","Tableau"],["Backend Developer","Node.js","MongoDB"],
 ["Product Designer","Figma","Research"],["QA Engineer","Playwright","JavaScript"],
 ["Cloud Engineer","Linux","Docker"],["Accountant","Excel","IFRS"]];
const first="Aida Dias Aruzhan Alina Askar Miras Dana Adil Aliya Kamila Timur Nura Zhan Ayan Amir Mira Laura Diana Madina Damir".split(" ");
const last="Sapar Karim Omar Beken Asyl Nurlan Akhmet Ilyas Rakhim Malik Sultan Arman Duman Iskak Kanat Zhaksy Eren Serik Marat Aman".split(" ");
const candidates=rows(400,i=>{
  const name=first[(i-1)%20]+" "+last[Math.floor((i-1)/20)];
  return {_id:oid("2",i),name,email:name.toLowerCase().replace(" ",".")+"@example.org",
    skills:[...roles[(i-1)%6].slice(1),pick(["English","Python","Agile"])],joinedAt:date(rnd()*80-100)};
});
const days=[0];
const vacancies=rows(180,i=>{
  const {_id,name}=companies[i===1?0:Math.floor(rnd()**2*24)];
  days.push(i===1?260:i===180?320:Math.floor(rnd()*315));
  return {_id:oid("3",i),company:{_id,name},title:roles[(i-1)%6][0],
    location:{city:i===1?"Astana":pick(["Astana","Almaty","Almaty","Karaganda","Shymkent"]),
      mode:i===1?"hybrid":pick(["hybrid","onsite","onsite","remote"])},
    monthlyKzt:250000+50000*Math.floor(rnd()*21),
    status:i>174?"draft":days[i]<230?"closed":"open",createdAt:date(days[i]),
    views:i>174?0:100+Math.floor(4800*rnd()**3)};
});
const applications=[], interviews=[], pairs=new Set(), filled=new Set();
while(applications.length<1800){
  const i=applications.length+1;
  const v=i===1?1:1+Math.floor(rnd()**1.65*174);
  const c=i===1?1:1+Math.floor(rnd()*400);
  if ((c-1)%6!==(v-1)%6 && rnd()<0.88) continue;
  const pair=c+"/"+v;
  if(pairs.has(pair)||pair==="400/1") continue;
  pairs.add(pair);
  const day=days[v]+rnd()*32;
  let stage=i===1?"interview":i===2?"submitted":days[v]<230?
    pick(["rejected","rejected","rejected","rejected","hired"]):
    pick(["submitted","submitted","review","review","interview","rejected"]);
  if(stage==="hired"){ if(filled.has(v)) stage="rejected"; else filled.add(v); }
  applications.push({_id:oid("4",i),candidateId:oid("2",c),vacancyId:oid("3",v),stage,appliedAt:date(day)});
  if(stage==="interview"||stage==="hired"||(stage==="rejected"&&rnd()<0.09)){
    for(let k=0,n=rnd()<.24?2:1;k<n;k++){
      interviews.push({_id:oid("5",interviews.length+1),applicationId:oid("4",i),
        startsAt:date(Math.ceil(day)+3+7*k+(9+Math.floor(rnd()*8))/24),
        minutes:pick([30,45,60]),channel:pick(["video","video","office","phone"])});
    }
  }
}
for(const [name,docs] of Object.entries({companies,candidates,vacancies,applications,interviews})){
  fs.writeFileSync(name+".json",JSON.stringify(docs,null,2)+"\n");
  fs.writeFileSync("samples/"+name+".json",JSON.stringify(docs[0],null,2)+"\n");
  console.log(name,docs.length);
}
