// Q07 (operation 7). Can we count one detail view of an open vacancy?
printjson(db.vacancies.updateOne({
  _id:ObjectId("300000000000000000000001"),status:"open"
},{$inc:{views:Int32(1)}}));
