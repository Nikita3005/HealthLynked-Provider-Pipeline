# HealthLynked Provider & Practice Directory Update Pipeline

Author: Nikita Gajbhiye

Competition: HealthLynked Provider & Practice Directory Update Pipeline

Submission Type: Hybrid Submission (Architecture + Working Prototype)

Date: June 2026

# Executive Summary

Healthcare provider information changes frequently due to provider movement, practice mergers, address changes, phone number updates, specialty changes, and provider retirement. Maintaining accurate provider directories manually is expensive, time-consuming, and difficult to scale.

This proposal presents a scalable AI-powered provider directory update pipeline that continuously validates provider and practice information using trusted public healthcare sources. The system automatically detects outdated records, validates changes using multiple trusted sources, assigns confidence scores, and determines whether updates should be automatically applied or routed for human review.

The proposed solution prioritizes accuracy, explainability, scalability, and cost efficiency while maintaining a complete audit trail of every update.

# Problem Statement

HealthLynked maintains a provider directory used by patients to locate healthcare providers and practices.

Provider information frequently becomes outdated because:

* Providers move to new practices
* Practice locations change
* Phone numbers change
* Practices merge or rebrand
* Providers become inactive or retire
* Multiple data sources may contain conflicting information

Manual verification is expensive and does not scale to large provider databases.

A repeatable and automated solution is required to continuously maintain directory accuracy while minimizing operational costs.


# System Architecture

The proposed architecture consists of the following stages:

1. Risk Detection Engine
2. Source Collection Layer
3. Data Normalization
4. Record Matching
5. Duplicate Detection
6. Provider Movement Detection
7. Confidence Scoring
8. Automated Decision Engine
9. Human Review Queue
10. Audit Logging

Each stage is designed to minimize unnecessary processing while maintaining high update accuracy.

# Data Sources

| Source                   | Purpose                 | Reliability | Cost |
| ------------------------ | ----------------------- | ----------- | ---- |
| NPI Registry             | Provider Verification   | High        | Free |
| CMS Provider Data        | Address Verification    | High        | Free |
| State Medical Boards     | License Validation      | High        | Free |
| Practice Websites        | Practice Verification   | Medium-High | Free |
| Google Business Profiles | Supplemental Validation | Medium      | Free |

# Implemented Features

The MVP prototype includes:

* Provider Change Detection
* Provider Movement Detection
* Duplicate Detection
* Confidence Scoring
* Automated Update Recommendations
* Audit Logging
* Human Review Dashboard

The prototype demonstrates the core functionality required to maintain provider directory accuracy.

# Confidence Scoring

Confidence scores determine whether updates should be automatically applied or routed for manual review.

Formula:

Confidence Score =
40% Source Reliability +
30% Source Agreement +
20% Data Consistency +
10% Data Recency

Decision Thresholds:

* Confidence ≥ 0.90 → Auto Update
* Confidence 0.70–0.89 → Human Review
* Confidence < 0.70 → Reject Update

# Human Review Workflow

Updates with conflicting source information or low confidence scores are routed to a human review queue.

Reviewers can:

* Accept Updates
* Reject Updates
* Request Additional Validation

This reduces manual effort while ensuring data quality.

# Cost Optimization Strategy

The system minimizes operational costs by:

* Prioritizing free public data sources
* Using risk-based record selection
* Limiting LLM usage to exceptional cases
* Avoiding unnecessary re-validation

Estimated Costs:

| Records   | Estimated Cost |
| --------- | -------------- |
| 1,000     | $1–3           |
| 10,000    | $10–30         |
| 100,000   | $100–300       |
| 1,000,000 | $1,000–3,000   |

# Scalability

The architecture is designed to support millions of provider records.

Scalability techniques include:

* Batch Processing
* Incremental Updates
* Source Caching
* Risk-Based Prioritization
* Parallel Processing

These approaches reduce computational costs while maintaining performance.
