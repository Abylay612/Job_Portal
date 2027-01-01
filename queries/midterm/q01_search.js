// Q01 (operation 1). Which open Astana jobs offer flexible work?
printjson(db.vacancies.find({
  status:"open", "location.city":"Astana",
  "location.mode":{$in:["remote","hybrid"]}
},{_id:0,title:1,"company.name":1,monthlyKzt:1})
.sort({createdAt:-1,_id:-1}).limit(2).toArray());
