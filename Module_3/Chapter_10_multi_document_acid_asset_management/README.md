# Chapter 10: Multi-document ACID asset management

## Aim
Transfer money between two portfolios and create an audit record using a MongoDB transaction.

## Requirements
MongoDB Community Server running locally and `mongosh` installed.

## Run steps
Run from this chapter folder:
```bash
mongosh asset_db code/asset_transfer.js | tee output/run_output.txt
```

## Notes
MongoDB transactions require a replica set or sharded cluster. A standalone MongoDB server will reject transaction operations. Only claim success if commit completes.
