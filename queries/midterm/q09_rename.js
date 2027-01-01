// Q09 (operation 11). How do we propagate a verified employer rename?
const key=ObjectId("100000000000000000000001");
const label="Steppe Digital Systems";
const wc={writeConcern:{w:"majority",j:true}};
const master=db.companies.updateOne({_id:key},{$set:{name:label}},wc);
if(master.matchedCount!==1) throw Error("Missing company");
const copies=db.vacancies.updateMany({"company._id":key},
  {$set:{"company.name":label}},wc);
printjson({master:master.matchedCount,refreshed:copies.modifiedCount});
