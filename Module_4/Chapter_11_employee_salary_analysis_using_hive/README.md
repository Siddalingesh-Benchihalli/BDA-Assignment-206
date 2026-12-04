# Chapter 11: Employee salary analysis using Apache Hive

## Aim
Create an Employee table, insert five employees and display salaries above Rs. 50,000.

## Requirements
Hive configured with Hadoop. A Python local fallback is included.

## Run steps
**Hive**
```bash
hive -f code/employee_salary.hql
```
**Local fallback**
```bash
python3 code/employee_salary_local.py | tee output/run_output.txt
```

## Notes
The HQL file is the Hive practical. The Python fallback demonstrates the filter only.
