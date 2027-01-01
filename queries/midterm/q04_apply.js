// Q04 (operation 4). Can Damir Aman apply for the open analyst role?
printjson(db.applications.insertOne({
  _id:ObjectId("410000000000000000000001"),
  candidateId:ObjectId("200000000000000000000400"),
  vacancyId:ObjectId("300000000000000000000001"),
  appliedAt:ISODate("2026-12-20T09:00:00Z"),stage:"submitted"
},{writeConcern:{w:"majority",j:true}}));
