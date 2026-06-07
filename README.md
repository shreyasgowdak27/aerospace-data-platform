# Containerized End-to-End ETL Data Platform

## 📌 Project Overview
This platform acts as an automated ingestion engine designed to bridge the gap between unstructured network data and relational analytics warehouses. The system extracts semi-structured live telemetry from an external REST API, flattens deeply nested JSON layers, maps strict relational data types, and streams the cleaned records into an isolated, containerized database.

## 🏗️ System Architecture
- **Inbound Data Layer:** External REST API (JSON payloads).
- **Compute & Transformation Engine:** Python 3.14 isolated runtime sandbox.
- **Storage Infrastructure:** PostgreSQL 15 deployed inside a Docker Container via Docker Compose, backed by localized persistent storage volumes.

## 🛠️ Key Data Engineering Challenges Resolved
1. **Infrastructure Isolation via Docker:** Avoided local environment configuration drift by defining the storage infrastructure completely as code. The entire database system can be torn down and spun up globally with a single command.
2. **Data Normalization & Flattening:** Engineered a custom parsing script to handle nested API dictionary layers, safely unpacking parent-child records into clean, flat relational database columns.
3. **Temporal Compliance:** Standardized unstructured string-based network timestamps into true timezone-aware `TIMESTAMP` formats to ensure reliable downstream analytical indexing.
4. **Idempotency & Data Quality:** Implemented an `UPSERT` transaction strategy (`ON CONFLICT DO NOTHING`) leveraging unique primary keys to prevent duplicate records and ensure target table integrity across multiple script executions.