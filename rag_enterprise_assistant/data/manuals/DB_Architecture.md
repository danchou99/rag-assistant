# Database Architecture

Our primary databases use PostgreSQL. User data is partitioned by region (US-East, EU-Central). Read replicas are scaled automatically based on load.