# Research and Engineering Methodology

The Statistics Map describes the subject. This page describes how the project
moves through it.

## Responsibility of documents

| Document | Role | Question |
| --- | --- | --- |
| Statistics Map | Methodology of inference | What is statistical inference? |
| Research Ticket | Research tactics | What exactly are we investigating now? |
| Experiments | Practice | How do we test the theory on a real server? |
| Architecture | System design | How should the future inference engine be structured? |
| Engineering Decisions | Decision record | Which engineering decisions were made, and why? |
| Implementation Tickets | Implementation | Which concrete steps build the accepted design? |

## Development cycle

```text
Statistics Map
      |
      v
Research Ticket
      |
      v
Experiments on the permanent server testbed
      |
      v
Architecture + ADR
      |
      v
Implementation Tickets
```

Architecture is not invented in advance. It is extracted gradually from
mathematical research, computational structure, and reproducible experiments.

## Three parallel tracks

### Research

Understand the statistical method, its estimator, assumptions, uncertainty,
and failure conditions.

### Practice

Apply the method to the permanent server testbed. Preserve observations,
measure uncertainty, and search for evidence against the current version.

### Engineering

Extract reusable computational primitives, assign responsibilities to C++23,
CLIPS, and other components, record decisions, and create implementation
tickets.

An engineering decision must be supported by theory or practice. A convenient
implementation idea alone is not an architectural argument.

## Working rule

Before starting a new topic, identify:

1. its place on the Statistics Map;
2. its connection to the active Research Ticket;
3. its practical value for the project.

Interesting branches are recorded separately instead of silently replacing
the main research line.

The current state of these tracks is maintained in the
[Russian working page](Research-and-Engineering-Methodology-RU.md).
