SELECT * FROM read_csv({{ source("s3_aipnet", "4-digit-hs02") }});

