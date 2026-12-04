# Chapter 2: College student database migration

## Aim
Store student records in a relational MySQL table and a MongoDB collection, then compare retrieval.

## Requirements
MySQL Server for SQL; MongoDB Community Server and mongosh for MongoDB. A local SQLite/JSON fallback is included.

## Run steps
**MySQL**
```bash
sudo mysql < code/mysql_setup.sql
sudo mysql -e "USE college_db; SELECT * FROM student;"
```
**MongoDB**
```bash
mongosh college_db code/mongodb_setup.js
```
**Local fallback**
```bash
python3 code/local_migration_demo.py
```

## Notes
MySQL stores rows in a defined table schema. MongoDB stores flexible documents. The local SQLite/JSON script is a learning fallback, not a live database migration.
