db.products.deleteMany({});
db.products.insertMany([
 {sku:"E101",title:"Smart TV",category:"Electronics",base_price:30000,inventory_count:10,attributes:{warranty_period_months:24,screen_size:55}},
 {sku:"A101",title:"Cotton Shirt",category:"Apparel",base_price:799,inventory_count:50,attributes:{size:"L",material:"Cotton"}},
 {sku:"G101",title:"Apples",category:"Fresh Groceries",base_price:180,inventory_count:100,attributes:{unit:"kg"}}
]);
db.products.createIndex({category:1,base_price:1});
db.products.createIndex({"attributes.$**":1});
print("Warranty >= 12 months");db.products.find({"attributes.warranty_period_months":{$gte:12}}).forEach(printjson);
print("Apparel");db.products.find({category:"Apparel"}).forEach(printjson);
print("Inventory summary");
db.products.aggregate([{$group:{_id:"$category",items:{$sum:"$inventory_count"},stock_value:{$sum:{$multiply:["$base_price","$inventory_count"]}},average_price:{$avg:"$base_price"}}}]).forEach(printjson);
