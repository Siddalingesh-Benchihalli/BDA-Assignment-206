db.Books.deleteMany({});
db.Books.insertMany([
 {book_id:"B101",title:"Database System Concepts",author:"Abraham Silberschatz",category:"Database",year:2019},
 {book_id:"B102",title:"Python for Data Analysis",author:"Wes McKinney",category:"Programming",year:2022},
 {book_id:"B103",title:"Big Data Fundamentals",author:"Thomas Erl",category:"Big Data",year:2020}
]);
print("All books");db.Books.find().forEach(printjson);
db.Books.updateOne({book_id:"B103"},{$set:{author:"Thomas Erl and Wajid Khattak"}});
print("Updated book");db.Books.find({book_id:"B103"}).forEach(printjson);
db.Books.deleteOne({book_id:"B102"});
print("Remaining books");db.Books.find().forEach(printjson);
