db = db.getSiblingDB("job_portal");
for (const [source,field,target] of [
  ["vacancies","company._id","companies"],
  ["applications","candidateId","candidates"],
  ["applications","vacancyId","vacancies"],
  ["interviews","applicationId","applications"]
]) {
  const broken=db[source].aggregate([
    {$lookup:{from:target,localField:field,foreignField:"_id",as:"parent"}},
    {$match:{"parent.0":{$exists:false}}},{$count:"n"}
  ]).toArray();
  print(source,field,"orphans",broken[0]?.n??0);
  if(broken.length) throw Error("Broken reference");
}
const drift=db.vacancies.aggregate([
  {$lookup:{from:"companies",localField:"company._id",foreignField:"_id",as:"owner"}},
  {$unwind:"$owner"},{$match:{$expr:{$ne:["$company.name","$owner.name"]}}}
]).toArray();
if(drift.length) throw Error("Company copy mismatch");
print("Company names consistent");
