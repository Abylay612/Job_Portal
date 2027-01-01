// Empty database only. Fail before changing any existing collection.
db = db.getSiblingDB("job_portal");
if (db.getCollectionNames().length) throw Error("Expected empty job_portal");
const id = {bsonType:"objectId"}, date = {bsonType:"date"};
const str = (minLength,maxLength) => ({bsonType:"string",minLength,maxLength});
const choice = (...values) => ({bsonType:"string",enum:values});
const obj = properties => ({bsonType:"object",required:Object.keys(properties),
  additionalProperties:false,properties});
const integer = (minimum,maximum) => ({bsonType:"int",minimum,maximum});
const nameRule = str(3,80);
const skills = {bsonType:"array",minItems:1,maxItems:12,uniqueItems:true,items:str(1,32)};
const definitions = {
  companies: {_id:id,name:nameRule,sector:str(2,40),createdAt:date},
  candidates: {_id:id,name:nameRule,email:{...str(6,120),pattern:"^[^@ ]+@[^@ ]+[.][a-z]+$"},
    skills,joinedAt:date},
  vacancies: {_id:id,company:obj({_id:id,name:nameRule}),title:str(3,90),
    location:obj({city:str(2,50),mode:choice("remote","hybrid","onsite")}),
    monthlyKzt:integer(85000,5000000),status:choice("draft","open","closed"),
    createdAt:date,views:integer(0,2000000000)},
  applications: {_id:id,candidateId:id,vacancyId:id,appliedAt:date,
    stage:choice("submitted","review","interview","rejected","hired")},
  interviews: {_id:id,applicationId:id,startsAt:date,
    minutes:integer(15,180),channel:choice("video","office","phone")}
};
for (const [key,fields] of Object.entries(definitions)) {
  db.createCollection(key,{validator:{$jsonSchema:obj(fields)},
    validationLevel:"strict",validationAction:"error"});
}
db.applications.createIndex({candidateId:1,vacancyId:1},{unique:true});
db.candidates.createIndex({email:1},{unique:true});
print("Five collections created with two uniqueness constraints.");
