from pyspark.sql import SparkSession
from pyspark.sql.functions import count
spark=SparkSession.builder.appName("MovieReviewAnalysis").master("local[*]").getOrCreate()
data=[(1,"Inception","Brilliant story","Positive"),(2,"Titanic","Unforgettable romance","Positive"),(3,"Avatar","Visually amazing","Positive"),(4,"Cats","Poor acting","Negative"),(5,"Gladiator","Great action","Positive"),(6,"Tenet","Too complicated","Negative"),(7,"Interstellar","Beautiful","Positive"),(8,"Morbius","Weak characters","Negative"),(9,"Joker","Brilliantly acted","Positive"),(10,"Dragonball Evolution","Boring","Negative")]
df=spark.createDataFrame(data,["review_id","movie","review","sentiment"])
print("DataFrame result");df.groupBy("sentiment").agg(count("*").alias("count")).show()
df.createOrReplaceTempView("reviews")
print("Spark SQL result");spark.sql("SELECT sentiment,COUNT(*) AS total FROM reviews GROUP BY sentiment ORDER BY sentiment").show()
spark.stop()
