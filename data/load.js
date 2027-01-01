db = db.getSiblingDB("job_portal");
for (const name of ["candidates","vacancies","applications","interviews"]) {
  const documents=EJSON.parse(fs.readFileSync("data/"+name+".json","utf8"));
  db[name].insertMany(documents,{ordered:true});
  print(name,db[name].countDocuments());
}
