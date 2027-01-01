// Q03 (operation 3). Who is still in contention for the analyst job?
printjson(db.applications.aggregate([
  {$match:{vacancyId:ObjectId("300000000000000000000001"),
    $nor:[{stage:"rejected"},{stage:"hired"}]}},
  {$sort:{appliedAt:-1,_id:-1}},{$limit:2},
  {$lookup:{from:"candidates",localField:"candidateId",
    foreignField:"_id",as:"person"}},
  {$unwind:"$person"},
  {$project:{_id:0,name:"$person.name",skills:"$person.skills",stage:1}}
]).toArray());
