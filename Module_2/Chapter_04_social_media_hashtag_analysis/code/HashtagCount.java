import java.io.IOException;
import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.*;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

public class HashtagCount {
 public static class Map extends Mapper<Object,Text,Text,IntWritable> {
  private static final IntWritable ONE=new IntWritable(1); private final Text tag=new Text();
  public void map(Object key,Text value,Context c)throws IOException,InterruptedException {
   java.util.regex.Matcher m=java.util.regex.Pattern.compile("#[A-Za-z0-9_]+").matcher(value.toString().toLowerCase());
   while(m.find()){tag.set(m.group());c.write(tag,ONE);}
  }
 }
 public static class Reduce extends Reducer<Text,IntWritable,Text,IntWritable> {
  public void reduce(Text k,Iterable<IntWritable> vals,Context c)throws IOException,InterruptedException {
   int sum=0;for(IntWritable v:vals)sum+=v.get();c.write(k,new IntWritable(sum));
  }
 }
 public static void main(String[] args)throws Exception {
  if(args.length!=2)throw new IllegalArgumentException("Usage: HashtagCount <input> <output>");
  Job job=Job.getInstance(new Configuration(),"hashtag count");job.setJarByClass(HashtagCount.class);
  job.setMapperClass(Map.class);job.setCombinerClass(Reduce.class);job.setReducerClass(Reduce.class);
  job.setOutputKeyClass(Text.class);job.setOutputValueClass(IntWritable.class);
  FileInputFormat.addInputPath(job,new Path(args[0]));FileOutputFormat.setOutputPath(job,new Path(args[1]));
  System.exit(job.waitForCompletion(true)?0:1);
 }
}
