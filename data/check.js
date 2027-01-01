// Baseline only. Compare stored BSON documents with the deterministic JSON files.
db=db.getSiblingDB("job_portal");
for(const n of ["companies","vacancies","candidates","applications","interviews"]){
  const docs=EJSON.parse(fs.readFileSync("data/"+n+".json","utf8"));
  const stored=db[n].find().sort({_id:1}).toArray();
  function canonical(x){
    if(Array.isArray(x)) return x.map(canonical);
    if(x && typeof x==="object")
      return Object.fromEntries(Object.keys(x).sort().map(k=>[k,canonical(x[k])]));
    return x;
  }
  const normalize=x=>JSON.stringify(canonical(JSON.parse(EJSON.stringify(x))));
  if(normalize(stored)!==normalize(docs)) throw Error("Mismatch "+n);
  print(n,stored.length,"match");
}
