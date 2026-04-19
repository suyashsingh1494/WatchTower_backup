# Project Watchtower: Mission Scope & Requirements

The goal of Project Watchtower is to build an autonomous job monitoring system that identifies high-impact Data and Analytics Engineering roles at market-leading organizations.

## 🎯 Targeted Roles
1. **Data Engineer**
2. **Analytics Engineer**
3. **Staff/Senior roles** (High-Compensation Focus)

## 🏢 Mega-Fleet Taxonomy (50+ Companies)

### 🏛 Industry Giants (Big Tech)
*Monitored via high-level ATS boards or manual deep-dives:*
- **NVIDIA** (Lever: `nvidia`)
- **Salesforce** (Greenhouse: `salesforce`)
- **Adobe** (Lever: `adobe`)
- **Oracle** (Manual)
- **FAANG (Google, Meta, MSFT, Apple, Amazon)** (Manual Search Section)

### 🧠 AI & Research Leaders
*Autonomous Greenhouse/Lever scanning active:*
- **OpenAI** (Greenhouse: `openai`)
- **Anthropic** (Greenhouse: `anthropic`)
- **Databricks** (Greenhouse: `databricks`)
- **Snowflake** (Greenhouse: `snowflake`)
- **Palantir** (Greenhouse: `palantir`)
- **Cohere** (Lever: `cohere`)
- **Scale AI** (Greenhouse: `scaleai`)
- **Perplexity AI** (Greenhouse: `perplexity`)
- **Mistral AI** (Mistral.ai)
- **Hugging Face** (Workable)

### 📈 High-Growth Tech / SaaS
- **Stripe** (Greenhouse: `stripe`)
- **Airbnb** (Greenhouse: `airbnb`)
- **DoorDash** (Greenhouse: `doordash`)
- **Uber** (Lever: `uber`)
- **Coinbase** (Greenhouse: `coinbase`)
- **Block (Square)** (Lever: `block`)
- **Shopify** (Greenhouse: `shopify`)
- **Atlassian** (Lever: `atlassian`)
- **Figma** (Lever: `figma`)
- **Notion** (Greenhouse: `notion`)

### 🏗 Data & Infrastructure
- **Confluent** (Greenhouse: `confluent`)
- **MongoDB** (Greenhouse: `mongodb`)
- **HashiCorp** (Greenhouse: `hashicorp`)
- **Elastic** (Greenhouse: `elastic`)
- **Cloudflare** (Greenhouse: `cloudflare`)
- **Datadog** (Greenhouse: `datadog`)
- **Grafana Labs** (Greenhouse: `grafanalabs`)
- **Splunk** (Greenhouse: `splunk`)
- **Redis** (Greenhouse: `redis`)
- **Fivetran** (Greenhouse: `fivetran`)

### 🚀 Specialized & Disruptive
- **Anduril Industries** (Lever: `anduril`)
- **Relativity Space** (Greenhouse: `relativity`)
- **Astranis** (Greenhouse: `astranis`)
- **Commonwealth Fusion Systems** (Greenhouse: `cfs`)
- **Neuralink** (Greenhouse: `neuralink`)
- **Aurora** (Greenhouse: `aurora`)
- **Waymo** (Manual)
- **Zscaler** (Greenhouse: `zscaler`)
- **Rippling** (Lever: `rippling`)

## 📋 Functional Requirements
- **FR1**: Crawl 50+ career boards every 6 hours using Greenhouse/Lever APIs.
- **FR2**: Identify new postings for target roles.
- **FR3**: Flag "Elite" roles (Staff/Senior/Principal) with $500k+ potential.
- **FR4**: Notify the Manager immediately via Telegram with categorized alerts.
- **FR5**: Maintain a persistent historical record to avoid duplicate notifications.
