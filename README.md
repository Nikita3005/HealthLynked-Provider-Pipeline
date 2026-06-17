# HealthLynked Provider & Practice Directory Update Pipeline

## Overview

This project was developed for the HealthLynked Provider & Practice Directory Update Pipeline Hackathon.

The goal is to create a scalable and cost-efficient AI-powered system capable of continuously validating and updating healthcare provider and practice directory information.

The solution combines provider change detection, provider movement detection, duplicate detection, confidence scoring, audit logging, and human review workflows to maintain directory accuracy while minimizing operational costs.

---

## Problem Statement

Healthcare provider information changes frequently due to:

- Provider movement between practices
- Practice mergers and rebranding
- Address changes
- Phone number updates
- Provider retirement or inactivity
- Conflicting information across sources
- Duplicate provider records

Manual maintenance is expensive and difficult to scale.

---

## Proposed Solution

The system continuously:

1. Identifies potentially outdated provider records
2. Collects information from trusted public sources
3. Normalizes provider and practice data
4. Detects changes and inconsistencies
5. Calculates confidence scores
6. Determines update actions
7. Routes uncertain records for human review
8. Maintains a complete audit trail

---

## Architecture

<img width="391" height="731" alt="architecture" src="https://github.com/user-attachments/assets/f36ae695-0d4c-4388-9623-c3c3588761df" />

HealthLynked Provider Database

↓

Risk Detection Engine

↓

Source Collection Layer

↓

NPI Registry | CMS | Practice Websites

↓

Data Normalization

↓

Record Matching

↓

Duplicate Detection

↓

Provider Movement Detection

↓

Confidence Scoring

↓

Auto Update / Human Review

↓

Audit Logging

↓

Updated Provider Directory

---

## Implemented Features

### Provider Change Detection

Detects changes in:

- Address
- Phone Number
- Practice Affiliation

### Provider Movement Detection

Identifies providers who have changed:

- Practice
- Physical Location

### Duplicate Detection

Uses fuzzy matching to identify potential duplicate provider records.

### Confidence Scoring

Assigns confidence scores based on source reliability and validation evidence.

### Automated Decision Engine

Determines whether records should be:

- Auto Updated
- Sent for Human Review
- Rejected

### Audit Logging

Maintains a complete history of all detected changes and update decisions.

### Human Review Dashboard

Streamlit-based dashboard for reviewing detected changes and update recommendations.

---

## Technology Stack

| Component | Technology |
|------------|------------|
| Language | Python |
| Dashboard | Streamlit |
| Data Processing | Pandas |
| Matching | RapidFuzz |
| Record Linkage | RecordLinkage |
| Storage | CSV / JSON |
| Architecture Diagram | Draw.io |

---

## Project Structure

```text
prototype/
├── app/
├── dashboard/
├── data/
└── outputs/

proposal/
diagrams/
screenshots/
README.md
```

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

## Sample Output

```json
{
  "provider_id": "HL001",
  "change_detected": true,
  "confidence": 0.95,
  "action": "AUTO_UPDATE",
  "movement": {
    "movement_detected": true,
    "event": "PROVIDER_MOVED"
  }
}
```

## Cost Optimization

The architecture minimizes operational costs through:

- Risk-based record selection
- Free public healthcare data sources
- Incremental processing
- Confidence-based automation
- Limited manual review

---

## Scalability

The architecture is designed to scale to millions of provider records through:

- Batch Processing
- Incremental Updates
- Source Caching
- Risk-Based Prioritization
- Parallel Processing

---

## Future Enhancements

- State Medical Board Integration
- Inactive Provider Detection
- Real-Time Monitoring
- Practice Rebranding Detection
- LLM-Assisted Conflict Resolution

---

## Competition Submission

Submission Type:

Hybrid Submission (Architecture + Working Prototype)

Includes:

- Technical Architecture Proposal
- Working MVP Prototype
- Human Review Dashboard
- Provider Movement Detection
- Duplicate Detection
- Confidence Scoring Framework
- Audit Logging System

---

## Author

Nikita Gajbhiye
