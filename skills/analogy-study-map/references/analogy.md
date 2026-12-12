# Choosing the analogy

The analogy is the backbone of the map: a good one lets the learner *predict* behaviour they haven't memorised
("the archive building is cheap but slow to fetch from" → Glacier). A bad one forces footnotes everywhere. Spend
the thinking here before drawing anything.

## Method

1. From the inventory, pull out the relation types the subject relies on most, for example:
   - containment / geography (Region ⊃ AZ ⊃ instance)
   - flow (request → load balancer → server → disk)
   - tiers of the same thing (hot / warm / cold storage; price vs speed)
   - control and protection (guards, permissions, rules)
   - scaling (hiring more staff, opening more counters)
   - lifecycle / time (things that age, expire, get archived)
2. For each candidate world, check every relation type: does the world have an everyday physical counterpart?
3. Check the variants: can each family of options be *one object in several versions*? (EC2 purchasing options =
   employment contracts; S3 storage classes = shelves from front-of-shop to deep-freeze warehouse.) This is what
   keeps the map readable: one object per concept, variants drawn as its versions.
4. Check cost/speed: can "cheaper but slower" and "dedicated vs shared" be read off the objects?
5. Check familiarity for this user (their job, city, interests mentioned in the conversation).
6. Note the biggest *break*: the place where the analogy would lead to a wrong exam answer. Every analogy has one;
   naming it is part of the deliverable (entry field `gap`).

Score each candidate 1–5 on: relation coverage, variant fit, cost/speed readability, familiarity. Recommend the
highest total, but say why in a sentence; a lower-scoring familiar world can beat a perfect but unfamiliar one.

## Showing the choice

Give the user, per candidate (2–3 candidates):

| 概念 | 比喻 |
|---|---|
| (6–8 of the most important concepts) | (their objects) |

plus one line "唔啱嘅地方: …" and the score line. Then ask with AskUserQuestion, recommended first.

## Candidate worlds (starting points, not a fixed list)

- **City / company (城市、公司)**: districts, reception, staff desks, warehouses, archive, guards, HR, CCTV.
  Strong for cloud infrastructure: geography, traffic flow, storage tiers, security, scaling.
- **Restaurant / central kitchen (餐廳、中央廚房)**: front desk, waiters, chefs, fridge vs freezer vs
  supplier, order tickets, health inspector. Strong for request/queue/worker systems, caching, data pipelines.
- **Hospital (醫院)**: triage, departments, records room, pharmacy, access badges. Strong for routing,
  permissions, records retention, compliance.
- **Airport (機場)**: check-in, security, gates, baggage system, control tower. Strong for networking,
  security layers, queues, schedules.
- **Human body (人體)**: organs, nerves, blood, immune system, memory. Strong for biology-like systems,
  monitoring, defence, signalling; weaker for pricing.
- **Factory / logistics (工廠、物流)**: production lines, warehouses, trucks, sorting centres. Strong for data
  engineering, ETL, batch vs streaming, throughput.
- **School (學校)**: classes, roles, timetables, exams, records. Strong for identity/roles, scheduling,
  organisational policy.

Mixing worlds is a smell: if one area needs a different world, it usually means the area should be its own zone
with a sub-theme that still lives in the same universe (the city's port, the hospital's lab), not a new universe.
