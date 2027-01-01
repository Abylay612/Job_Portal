// Q05 (operation 6). Can we book two follow-up rounds for Aida?
printjson(db.interviews.insertMany([21,23].map(day=>({
  _id:ObjectId("5100000000000000000000"+day),
  applicationId:ObjectId("400000000000000000000001"),
  startsAt:new Date(Date.UTC(2026,11,day,10)),
  minutes:45,channel:"video"
})),{writeConcern:{w:"majority",j:true}}));
