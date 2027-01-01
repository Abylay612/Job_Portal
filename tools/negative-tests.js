// Additional isolated tests against the fresh seed. Invalid changes must fail.
db=db.getSiblingDB("job_portal");
function expectError(code,action){
  try { action(); } catch(e){ if(e.code===code){ print("Rejected",code);return; } throw e; }
  throw Error("Missing expected failure "+code);
}
function invalid(name,patch){
  const {_id}=db[name].findOne();
  expectError(121,()=>db[name].updateOne({_id},{$set:patch}));
}
invalid("companies",{sector:"X"});
invalid("vacancies",{"location.mode":"unlisted"});
invalid("vacancies",{"company.name":"A"});
invalid("candidates",{skills:Array.from({length:13},(_,i)=>"Skill "+i)});
invalid("applications",{stage:"shortlisted"});
invalid("interviews",{minutes:Int32(181)});
const original=db.applications.findOne();
delete original._id;
expectError(11000,()=>db.applications.insertOne(original));
invalid("vacancies",{location:{city:"Astana"}});
invalid("vacancies",{"location.country":"Kazakhstan"});
invalid("applications",{candidateId:"200000000000000000000001"});
invalid("vacancies",{monthlyKzt:85000.5});
invalid("interviews",{startsAt:"2026-10-04"});
const profile=db.candidates.findOne();
delete profile._id;
expectError(11000,()=>db.candidates.insertOne(profile));
