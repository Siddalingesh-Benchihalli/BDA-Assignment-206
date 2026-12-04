db.students.deleteMany({});
db.students.insertMany([
 {student_id:1,name:"Rahul",department:"CSE",semester:4,email:"rahul@example.com",cgpa:8.7},
 {student_id:2,name:"Priya",department:"ISE",semester:4,email:"priya@example.com",cgpa:9.1},
 {student_id:3,name:"Amit",department:"ECE",semester:3,email:"amit@example.com",cgpa:7.8}
]);
print("All students"); db.students.find().forEach(printjson);
print("CGPA >= 8.5"); db.students.find({cgpa:{$gte:8.5}}).forEach(printjson);
print("Sorted by CGPA"); db.students.find().sort({cgpa:-1}).forEach(printjson);
db.students.createIndex({student_id:1},{unique:true});
