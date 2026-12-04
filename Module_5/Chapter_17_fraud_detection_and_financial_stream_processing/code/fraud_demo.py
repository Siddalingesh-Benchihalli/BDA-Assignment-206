from pyspark.sql import SparkSession
from pyspark.sql.functions import col
spark=SparkSession.builder.appName("FraudDemo").master("local[*]").getOrCreate()
tx=[("T1","C1",90000,"Bengaluru"),("T2","C1",1000,"Delhi"),("T3","C1",1200,"Mumbai"),("T4","C2",500,"Bengaluru"),("T5","C2",700,"Bengaluru"),("T6","C3",80000,"Bengaluru")]
profiles=[("C1",50000),("C2",100000),("C3",50000)]
transactions=spark.createDataFrame(tx,["txn_id","card_id","amount","city"])
cards=spark.createDataFrame(profiles,["card_id","limit_amount"])
joined=transactions.join(cards,"card_id")
risk=joined.withColumn("amount_spike",col("amount")>col("limit_amount")).withColumn("risk_score",col("amount_spike").cast("int")*40)
print("Transactions flagged by sample amount threshold")
risk.filter(col("risk_score")>=40).select("txn_id","card_id","amount","risk_score").show()
spark.stop()
