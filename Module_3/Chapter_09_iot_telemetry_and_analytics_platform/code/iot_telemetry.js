db.telemetry_buckets.deleteMany({});
db.telemetry_buckets.insertOne({device_id:"D1001",start_time:new Date(),readings:[
 {temperature:25,vibration:2.0,voltage:220},{temperature:26,vibration:2.1,voltage:221},{temperature:27,vibration:2.2,voltage:222}
],reading_count:3});
db.telemetry_buckets.createIndex({device_id:1,start_time:-1});
print("Readings");db.telemetry_buckets.find({device_id:"D1001"}).sort({start_time:-1}).forEach(printjson);
print("Temperature statistics");
db.telemetry_buckets.aggregate([{$unwind:"$readings"},{$group:{_id:"$device_id",average_temperature:{$avg:"$readings.temperature"},maximum_temperature:{$max:"$readings.temperature"},minimum_temperature:{$min:"$readings.temperature"},total_readings:{$sum:1}}}]).forEach(printjson);
