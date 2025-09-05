# FinSecure: Unified Compliance, Trading, and Fraud Prevention Platform

**FinSecure** is an integrated, AI-powered platform designed for the financial markets, merging the functionalities of three powerful projects: **Project Suraksha**, **BondLink**, and **RegAssure AI**. This unified platform provides a comprehensive solution for compliance, surveillance, fraud detection, and tokenized asset trading.

---

## Core Features

This platform combines the features of all three projects into a single, powerful toolkit for different stakeholders in the financial ecosystem.

### For Compliance Officers and Brokers (from RegAssure AI)

* **AI-Powered Anomaly Detection**: Utilizes machine learning models to detect anomalous trading activities in real-time.
* **Compliance Copilot**: A conversational AI, powered by a Retrieval-Augmented Generation (RAG) pipeline, to answer complex compliance questions based on regulatory documents.
* **Multi-Tenant Architecture**: Securely serves multiple brokerages from a single deployment, ensuring data isolation through row-level security.

### For Investors (from Project Suraksha)

* **Advisor & Intermediary Verification**: Instantly verify the credentials of SEBI-registered investment advisors and research analysts.
* **Media Authenticity Scanner**: Detect deepfakes and AI-manipulated media to combat misinformation.
* **Document Integrity Check**: Analyze documents for signs of digital tampering and forgery.

### For Traders and Financial Institutions (from BondLink)

* **Tokenized Bond Trading**: A complete platform for trading tokenized corporate bonds on the blockchain.
* **Order Matching Engine**: An efficient, in-memory matching engine to execute trades.
* **KYC Integration**: Ensures that only verified and compliant users can participate in the market.

---

### Component Breakdown

* **`services/`**: Contains all the backend microservices.
    * `api-gateway`: The main entry point for all frontend applications.
    * `alerting-service`: The service for trade monitoring and anomaly detection.
    * `rag-service`: The Compliance Copilot service.
    * `investor-protection-service`: The backend for the investor toolkit.
    * `bond-trading-service`: The backend for the bond trading platform.
* **`frontends/`**: Contains the user-facing applications.
    * `compliance-dashboard`: The React-based dashboard for compliance officers.
    * `investor-toolkit`: The Svelte-based UI for the investor protection tools.
    * `bond-trading-platform`: The Vue.js-based platform for trading tokenized bonds.
* **`smart-contracts/`**: The Ethereum smart contracts for the tokenized bonds.
* **`ml-models/`**: The machine learning models for anomaly detection, credibility scoring, and sentiment analysis.
* **`data-ingestion/`**: Scripts for ingesting data from various sources like SEBI, stock exchanges, and social media.
* **`database/`**: The database initialization scripts.
* **`docker-compose.yml`**: The Docker Compose file to orchestrate all the services.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| **Frontend Frameworks** | React, Vue.js, Svelte |
| **Backend Frameworks** | FastAPI (Python) |
| **Data Ingestion** | Apache Kafka |
| **Databases** | PostgreSQL, MySQL, Milvus |
| **Machine Learning** | Scikit-learn, TensorFlow, spaCy |
| **Blockchain** | Ethereum (Solidity) |
| **Containerization** | Docker |
| **Orchestration** | Docker Compose |

---

## Getting Started

### Prerequisites

* Docker and Docker Compose
* Node.js and npm
* Python 3.9+

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd finsecure
    ```

2.  **Configure Environment Variables:**
    Create a `.env` file in the root directory and populate it with the necessary environment variables from all the services.

3.  **Build and run the application:**
    ```bash
    docker-compose up --build -d
    ```

This will start all the services, databases, and frontends. You can then access the different frontends at their respective ports.