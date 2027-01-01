db = db.getSiblingDB("job_portal");
try {
  db.candidates.insertOne({name:"Malika Sapar",email:"malika@example.org",
    joinedAt:ISODate("2026-03-12"),skills:["SQL","SQL"]});
  throw Error("Duplicate skills accepted");
} catch (e) {
  if (e.code !== 121 || !JSON.stringify(e.errInfo).includes("uniqueItems")) throw e;
  print(e.code, e.message.split("\n")[0], "uniqueItems");
}
