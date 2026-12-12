---
layout: page
title: DrillBot
description: A multi-agent RAG system to answer drilling KPI queries
importance: 3
category: "LLM/NLP"
---

### Quick Summary

- Used LangChain to let users ask questions about time-series drilling sensor data
- Compiled comprehensive drilling knowledge base with Nabors Industries, including code for drilling KPI calculations, 40+ terminology definitions, 50+ FAQ answers covering business contexts, and database schema metadata
- Improved semantic search using Sentence Transformers for initial retrieval by evaluating the performance among 8 Sentence-BERT models

### Sample Architecture Diagram

{% include figure.liquid loading="eager" path="assets/img/drillbot-architecture.png" title="example image" class="img-fluid rounded z-depth-1" %}
