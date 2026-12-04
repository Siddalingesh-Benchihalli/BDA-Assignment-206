from pyspark.sql import SparkSession
from pyspark.sql.functions import desc,count
spark=SparkSession.builder.appName("PagePopularity").master("local[*]").getOrCreate()
visits=[("U1","/home"),("U2","/products"),("U3","/home"),("U1","/cart"),("U4","/home"),("U2","/cart"),("U5","/products"),("U3","/login"),("U6","/home"),("U4","/products"),("U2","/home"),("U3","/cart"),("U1","/products"),("U5","/login"),("U6","/contact"),("U4","/home"),("U5","/cart"),("U2","/contact"),("U3","/products"),("U1","/login"),("U6","/about")]
df=spark.createDataFrame(visits,["user_id","page"])
df.groupBy("page").agg(count("*").alias("visits")).orderBy(desc("visits"),"page").limit(5).show()
spark.stop()
