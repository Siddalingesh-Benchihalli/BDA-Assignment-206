# Chapter 4: Social media hashtag analysis

## Aim
Count the frequency of hashtags in sample social-media posts using the mapper/reducer counting idea.

## Requirements
Python 3 for local demonstration. Hadoop and Java are optional for true Hadoop MapReduce.

## Run steps
**Local demonstration**
```bash
python3 code/hashtag_count.py data/posts.txt | tee output/run_output.txt
```
**True Hadoop MapReduce (optional):** follow `code/HADOOP_RUN.md`.

## Notes
The Python version demonstrates counting locally, not a Hadoop MapReduce job.
