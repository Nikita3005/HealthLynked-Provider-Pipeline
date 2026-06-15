# HealthLynked Provider & Practice Directory Update Pipeline

## Overview

This project provides a scalable and cost-efficient AI-powered pipeline for maintaining healthcare provider and practice directory accuracy.

The system automatically detects outdated provider information, validates updates using trusted public sources, calculates confidence scores, detects provider movement and duplicate records, and routes uncertain updates for human review.

## Implemented Features

* Provider Change Detection
* Provider Movement Detection
* Duplicate Detection
* Confidence Scoring
* Audit Logging
* Human Review Dashboard
* Automated Update Recommendations

## Technology Stack

* Python
* Pandas
* Streamlit
* RapidFuzz
* RecordLinkage
* DuckDB
* Draw.io

## Running the Pipeline

```bash
cd prototype/app
python pipeline.py
```

## Running the Dashboard

```bash
cd prototype/dashboard
streamlit run review_app.py
```

## Future Enhancements

* State Board Integration
* Inactive Provider Detection
* Real-Time Monitoring
* Advanced Conflict Resolution
* Automated Practice Rebranding Detection
