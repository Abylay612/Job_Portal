// Read-only baseline audit. Run after import and before any demonstration writes.
db=db.getSiblingDB("job_portal");
const expected={
  companies:[24], candidates:[400,{email:1}], vacancies:[180],
  applications:[1800,{candidateId:1,vacancyId:1}], interviews:[424]
};
function check(ok,msg){ if(!ok) throw new Error(msg); }
const infos=db.getCollectionInfos().filter(c=>!c.name.startsWith("system."));
check(infos.length===5,"Expected five collections");
for (const [name,[count,unique]] of Object.entries(expected)){
  const coll=db[name], opt=infos.find(i=>i.name===name)?.options;
  check(opt?.validationLevel==="strict" && opt.validationAction==="error" &&
    opt.validator?.$jsonSchema?.additionalProperties===false,name+" validation options");
  check(coll.countDocuments()===count && coll.countDocuments(opt.validator)===count,
    name+" count or validator mismatch");
  const indexes=coll.getIndexes();
  check(indexes.some(i=>i.name==="_id_") && indexes.length===(unique?2:1),name+" indexes");
  if(unique) check(indexes.some(i=>i.unique && JSON.stringify(i.key)===JSON.stringify(unique)),
    name+" missing business constraint");
  const bytes=coll.aggregate([{$group:{_id:null,mean:{$avg:{$bsonSize:"$$ROOT"}}}}]).toArray()[0].mean;
  print(name,count,"valid, mean BSON bytes",bytes.toFixed(2),"indexes",indexes.map(i=>i.name).join(","));
}
const jobs=new Map(db.vacancies.find().toArray().map(d=>[d._id.toString(),d]));
const people=new Map(db.candidates.find().toArray().map(d=>[d._id.toString(),d]));
const apps=new Map(),rounds=new Map(),hired=new Set();
for(const a of db.applications.find().toArray()){
  const key=a.vacancyId.toString(), job=jobs.get(key),person=people.get(a.candidateId.toString());
  check(job && person && job.status!=="draft" && a.appliedAt>=job.createdAt &&
    a.appliedAt>=person.joinedAt,"Invalid application "+a._id);
  if(a.stage==="hired"){ check(!hired.has(key),"Two hires"); hired.add(key); }
  apps.set(a._id.toString(),a);
}
for(const i of db.interviews.find().toArray()){
  const key=i.applicationId.toString(), a=apps.get(key);
  check(a && i.startsAt>a.appliedAt && ["interview","hired","rejected"].includes(a.stage),
    "Invalid round "+i._id);
  rounds.set(key,(rounds.get(key)||0)+1);
}
for(const [k,a] of apps) if(["interview","hired"].includes(a.stage)) check(rounds.has(k),"Missing round");
const n=db.interviews.countDocuments(),second=[...rounds.values()].filter(x=>x===2).length;
check(rounds.size===338 && second===86 && n===rounds.size+second,"Round distribution changed");
print("Applications with interviews",rounds.size,"of",apps.size,"("+ (100*rounds.size/apps.size).toFixed(2)+"%)");
print("One round",rounds.size-second,"two rounds",second,"rounds per 100 applications",(100*n/apps.size).toFixed(2));
print("Baseline audit passed");
