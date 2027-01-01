// Q06 (operation 5). Can the recruiter move this submission into review?
printjson(db.applications.updateOne({
  _id:ObjectId("400000000000000000000002"),stage:"submitted"
},{$set:{stage:"review"}},{writeConcern:{w:"majority",j:true}}));
