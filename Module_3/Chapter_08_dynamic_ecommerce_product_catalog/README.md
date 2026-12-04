# Chapter 8: Dynamic e-commerce product catalog

## Aim
Store product categories with flexible nested attributes, create indexes and summarize inventory.

## Requirements
MongoDB Community Server running locally and `mongosh` installed.

## Run steps
Run from this chapter folder:
```bash
mongosh ecommerce_db code/ecommerce_catalog.js | tee output/run_output.txt
```

## Notes
Resets only the demo `products` collection. Wildcard indexes require a MongoDB version that supports them.
