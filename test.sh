└─> docker run --rm sagarnikam123/fuzzy-train:latest  --log-format logfmt  --lines-per-second 2 | py xtract.py --json timestamp message trace_id length
