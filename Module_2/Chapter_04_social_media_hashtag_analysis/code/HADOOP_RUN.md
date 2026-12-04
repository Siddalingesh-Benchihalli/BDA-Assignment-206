# Optional Hadoop MapReduce run
Only run after Hadoop/HDFS/YARN are configured:
```bash
hdfs dfs -mkdir -p /bda_hashtag_input
hdfs dfs -put -f data/posts.txt /bda_hashtag_input/
mkdir -p build
javac -classpath "$(hadoop classpath)" -d build code/HashtagCount.java
jar -cf code/hashtagcount.jar -C build .
hdfs dfs -rm -r -f /bda_hashtag_output
hadoop jar code/hashtagcount.jar HashtagCount /bda_hashtag_input /bda_hashtag_output
hdfs dfs -cat /bda_hashtag_output/part-r-00000
```
The remove command affects only the dedicated `/bda_hashtag_output` demo folder.
