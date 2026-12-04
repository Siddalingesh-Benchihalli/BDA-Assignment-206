from pyspark.sql import SparkSession
from pyspark.sql.functions import col,lower
spark=SparkSession.builder.appName("SearchRank").master("local[*]").getOrCreate()
docs=[("d1","Master Services Agreement","contract liability payment terms"),("d2","Contract Guide","contract terms and obligations"),("d3","Research Note","liability risk analysis"),("d4","Duplicate Copy","contract liability contract liability contract")]
df=spark.createDataFrame(docs,["id","title","body"])
scored=df
for term in ["contract","liability"]:
 scored=scored.withColumn(term+"_hit",(lower(col("body")).contains(term)).cast("int"))
scored=scored.withColumn("keyword_score",col("contract_hit")+col("liability_hit"))
scored.orderBy(col("keyword_score").desc(),"id").select("id","title","keyword_score").show(truncate=False)
spark.stop()
