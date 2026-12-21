# Master business context | G1 draft
## Public reference and scope
Netflix documented the transition from a Hadoop-oriented batch pipeline to Keystone with Kafka for batch and stream delivery in its February 2016 engineering article. The historical article reported approximately 500B events/day and 1.3 PB/day. These are historical context only, not our target or current Netflix statistics. This project independently implements the architectural concepts with synthetic playback events and Delta tables. 
References: https://netflixtechblog.com/evolution-of-the-netflix-data-pipeline-da246ca36905 and https://netflixtechblog.com/kafka-inside-keystone-pipeline-dd5aeabaf6bb.

## Business model and capability map
| Function | Decision enabled | Data required | Phase |
|---|---|---|---|
| Acquisition / marketing | Optimize acquisition funnel | Campaign, impressions, conversion | Later |
| Customer account / subscription | Retention and subscription health | Plan, lifecycle, payment status | Later |
| Content discovery | Improve discovery and engagement | Browse, search, viewing, catalog | Later |
| Playback experience | Detect playback failures and buffering | Session, event, device, duration | MVP |
| Content programming | Understand popularity | Title, engagement, geography | MVP exploratory |
| Engineering operations | Investigate telemetry and reliability | Error, device and event timestamps | MVP |
| Data platform | Ensure trusted and timely delivery | Run, source/target counts, rejects | MVP |
| Finance / advertising | Revenue and advertising analytics | Billing/ads facts | Later |
| AI and ML | Governed aggregate features | Gold products, quality signals | Later |

## MVP outcomes
- Product: quantify started sessions and successful playback endings by day, region and device.
- CX/engineering: identify high-error device and regional combinations, buffering time and error-rate changes.
- Data operations: reconcile all source records through layers, quantify duplicate, invalid, late and conflicting events; establish clear evidence before publishing Gold.
- Leadership: show how a Head of Data prioritizes a measurable MVP, allocates ownership, drives a quality bar and communicates decisions to business leaders.

## Discovery questions to close
What is the reporting grain, event-time timezone, session ID lifecycle, late arrival policy, retention, peak volume and tolerated cost? Which consumer owns metrics? Which quality thresholds hold releases? What access and data residency constraints apply? Educational assumptions: UTC; stable synthetic identifiers; no PII; batch first; 10k session baseline and 100k scale target; no managed streaming or paid model usage; error is a session with play_error and completion is a session ending with play_end, not completion of a title.
