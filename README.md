# Multi-Agent Enterprise Learning & Capacity Optimization System

### Track: Battle #2 — Reasoning Agents with Microsoft Foundry
**Category Entry:** Challenge A: Enterprise Learning System  
**Submission Status:** Production Prototype  

---

## 📋 Project Overview

This platform is a production-minded multi-agent intelligence application built on the **OSS Microsoft Agent Framework** and backed by **Microsoft Azure AI Foundry**. It automates internal team upskilling and certification management for enterprise engineering departments.

Instead of deploying a monolithic language model wrapper, this solution uses a sequence of **five specialized AI agents**. These agents decompose the problem space, pass state context sequentially, and ground their decisions dynamically using integrated mock representations of the **Microsoft IQ Intelligence Layers**.

### Core Value Proposition
* **Zero Hallucination Grounding:** Technical curricula and validation metrics are locked tightly to internal reference architecture guidelines.
* **Capacity-Aware Schedulers:** Training velocities automatically adjust based on localized employee calendar densities (meeting blocks vs. focus hours).
* **PII-Compliant Governance:** Operational risk summaries are derived and reported up to team managers without exposing personal indicators.

---

## 🏗️ Multi-Agent Architecture & Data Flow

The orchestrator manages a sequential execution loop, moving context across strict domain boundaries:

```text
[Data Sources] ──► Foundry IQ (Manuals) | Fabric IQ (Ontologies) | Work IQ (Calendars)
                        │
                        ▼
┌─────────────────────────────────────────┐
│ 1. Learning Path Curator Agent          │ ──► Maps target certifications to skills
└───────────────────┬─────────────────────┘
                    ▼
┌─────────────────────────────────────────┐
│ 2. Study Plan Generator Agent           │ ──► Slices curriculum into weekly milestones
└───────────────────┬─────────────────────┘
                    ▼
┌─────────────────────────────────────────┐
│ 3. Engagement Agent                     │ ──► Customizes reminder blocks around meetings
└───────────────────┬─────────────────────┘
                    ▼
┌─────────────────────────────────────────┐
│ 4. Assessment Agent                     │ ──► Generates cited verification questions
└───────────────────┬─────────────────────┘
                    ▼
┌─────────────────────────────────────────┐
│ 5. Manager Insights Agent               │ ──► Aggregates operational team risk vectors
└─────────────────────────────────────────┘