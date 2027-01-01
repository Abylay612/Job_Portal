// Q08 (operation 10). Can an admin remove this abandoned draft?
printjson(db.vacancies.deleteOne({
  _id:ObjectId("300000000000000000000180"),status:"draft",
  createdAt:{$lte:ISODate("2026-12-01")}
},{writeConcern:{w:"majority",j:true}}));
