# 03 Agent Workflow

## Orchestration Flow

```mermaid
sequenceDiagram
  participant User
  participant SDA as Spatial Data Agent
  participant RNA as Road Network Agent
  participant SBA as Scene Builder Agent
  participant AMA as Asset Management Agent
  participant SPA as Scenario Planner Agent
  participant SLA as Simulation Logic Agent
  participant DOC as Documentation Agent

  User->>SDA: define HKIA area of interest
  SDA->>RNA: provide cleaned road graph
  RNA->>SBA: provide road meshes and intersection metadata
  RNA->>SPA: provide candidate route corridors
  SBA->>AMA: register generated scene assets
  SPA->>SLA: provide scenario parameters
  AMA->>SLA: provide asset references
  SLA->>DOC: provide simulation assumptions
  SBA->>DOC: provide scene structure
  DOC->>User: generate portfolio-ready documentation
```

## Agent Implementation Plan

The current repository implements each agent as a Python module with a clear responsibility boundary. A future version can replace direct function calls with an agent runtime, but this PoC keeps orchestration transparent and auditable for technical review.

## Why This Matters

Smart mobility digital twins are multi-domain systems. The agent split demonstrates that the project is not only about making a 3D scene. It separates spatial reasoning, network processing, asset governance, scenario planning, and simulation logic.
