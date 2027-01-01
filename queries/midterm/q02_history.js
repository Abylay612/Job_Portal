// Q02 (operation 2). What are Aida's two latest application stages by job?
printjson(db.applications.aggregate([
  {$match:{candidateId:ObjectId("200000000000000000000001")}},
  {$sort:{appliedAt:-1,_id:-1}},{$limit:2},
  {$lookup:{from:"vacancies",localField:"vacancyId",
    foreignField:"_id",as:"job"}},
  {$unwind:"$job"},
  {$project:{_id:0,title:"$job.title",stage:1,employer:"$job.company.name"}}
]).toArray());
