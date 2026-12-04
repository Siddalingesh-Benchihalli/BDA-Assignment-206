# Chapter 9: IoT telemetry and analytics platform

## Aim
Store sensor readings in a time bucket and calculate temperature statistics.

## Requirements
MongoDB Community Server running locally and `mongosh` installed.

## Run steps
Run from this chapter folder:
```bash
mongosh iot_db code/iot_telemetry.js | tee output/run_output.txt
```

## Notes
Resets only the demo `telemetry_buckets` collection.
