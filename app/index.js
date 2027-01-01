const {MongoClient,ObjectId,Int32}=require("mongodb");
async function main(){
  if(!process.env.MONGODB_URI) throw Error("Set MONGODB_URI");
  const client=new MongoClient(process.env.MONGODB_URI);
  try {
    await client.connect();
    const jobs=client.db("job_portal").collection("vacancies");
    // Q01, operation 1
    const cards=await jobs.find({status:"open","location.city":"Astana",
      "location.mode":{$in:["remote","hybrid"]}},
      {projection:{_id:0,title:1,"company.name":1,monthlyKzt:1}})
      .sort({createdAt:-1,_id:-1}).limit(2).toArray();
    if(!cards.length) throw Error("Expected a matching card");
    console.log(cards);
    // Q07, operation 7. Separate simulated detail event with a known ID.
    const result=await jobs.updateOne({_id:new ObjectId("300000000000000000000001"),
      status:"open"},{$inc:{views:new Int32(1)}});
    if(result.modifiedCount!==1) throw Error("Expected one view");
    console.log("Views incremented",result.modifiedCount);
  } finally { await client.close(); }
}
main().catch(e=>{console.error(e.name,e.code);process.exitCode=1;});
