// Q10 (operation 8). Which open non-office roles fit a salary band?
printjson(db.vacancies.find({$and:[
  {status:{$ne:"closed"}},{status:{$not:{$eq:"draft"}}},
  {$or:[{"location.mode":"hybrid"},{"location.mode":"remote"}]},
  {monthlyKzt:{$gt:500000,$lte:950000}}
]},{_id:0,title:1,monthlyKzt:1,"location.mode":1})
.sort({monthlyKzt:-1,_id:1}).limit(2).toArray());
