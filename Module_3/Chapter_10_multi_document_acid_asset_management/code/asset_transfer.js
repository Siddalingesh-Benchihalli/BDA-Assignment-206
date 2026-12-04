db.portfolios.deleteMany({});db.ledger_logs.deleteMany({});
db.portfolios.insertMany([{portfolio_id:"P1001",cash_balance:50000},{portfolio_id:"P1002",cash_balance:20000}]);
print("Before");db.portfolios.find().forEach(printjson);
const session=db.getMongo().startSession();const sdb=session.getDatabase("asset_db");
try {
 session.startTransaction();
 sdb.portfolios.updateOne({portfolio_id:"P1001"},{$inc:{cash_balance:-5000}});
 sdb.portfolios.updateOne({portfolio_id:"P1002"},{$inc:{cash_balance:5000}});
 sdb.ledger_logs.insertOne({transaction_id:"TXN1001",from:"P1001",to:"P1002",amount:5000,created_at:new Date()});
 session.commitTransaction();print("Transaction committed.");
} catch(e) { session.abortTransaction();print("Transaction failed and aborted: "+e); }
finally { session.endSession(); }
print("After");db.portfolios.find().forEach(printjson);
print("Audit");db.ledger_logs.find({transaction_id:"TXN1001"}).forEach(printjson);
