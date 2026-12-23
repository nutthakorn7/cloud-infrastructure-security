# Lesson Plan — Local 07: VPC and network ACL rules

This is the short plan: what the lesson covers, when, and what to hand in. The instructor keeps the
detailed teaching plan offline. AWS Academy material is not copied here.

| Item | Plan |
|---|---|
| Course | Cloud Infrastructure and Security (02005097) |
| Lab folder | [`labs/lesson10-vpc-networking`](../../labs/lesson10-vpc-networking/) |
| First, in AWS Academy | Cloud Security Foundations Module 4 and Lab 4.1, *Securing VPC Resources by Using Security Groups* |
| When | Week 13 (Tue 2 Feb 2027, Lab 4.1) and Week 14 (Tue 9 Feb 2027, local workshop) |
| Time for the local work | 45–60 minutes |
| Rooms | C5R1 does Part 2 · C5R2 does Part 1 |
| Points | 7 (Technical 6 / Interdisciplinary 1), out of the 60 Local points |
| Due | Mon 15 Feb 2027, 23:59. Late work: see [SUBMISSION.md](../../SUBMISSION.md). |
| Hand in | Local07 Answer Sheet copy in Classroom, then **Turn in** (no PDF) |
| Course outcomes | CLO2, CLO3 |
| Slides | [Week 13 deck](../../slides/weekly-bridges/output/Week13_Cloud_Course_Bridge.pptx) · [Week 14 deck](../../slides/weekly-bridges/output/Week14_Cloud_Course_Bridge.pptx) |

## What you practise

- Compare security groups and network ACLs.
- Follow traffic through a VPC diagram.
- Trace network ACL rules and say which rule decides.
- Explain what a NAT gateway is for.
- Compare a vulnerable rule set with a fixed one. Check both unwanted and intended traffic.

## Before you start

- Study Module 4 and finish Lab 4.1.
- Bring your Week 03 VPC diagram.
- Part 2 only: Docker Desktop works and your copy of the repo is up to date.

## Time plan

| Time | Part 1 | Part 2 |
|---|---|---|
| Week 13 class | 5 briefing · 90 Lab 4.1 · 5 notes for Week 14 | The same |
| Week 14, 10 min | Review the VPC diagram | The same |
| Week 14, 25 min | Trace rules together | The same |
| Week 14, 45 min | Questions 1–5 | 2a: README Step-by-step (`:8113` and `:8114`), then 2b and 2c |
| Week 14, 20 min | Compare and feedback | The same |

Do only the Part for your room. The times are a guide.

## What to hand in

| Task | What you write |
|---|---|
| Part 1 | Five short answers |
| 2a | The rules and your requests, with the responses of both apps |
| 2b | The flaw in the AI answer and the right decision |
| 2c | 3–4 short sentences in plain words |

Use your own words, in Thai or English, and say if you used AI.

## Keep in mind

- The lab gives a decision only. It does not send real packets.
- HTTP 200 means that the app answered. Read `action` to see the decision.
- The lab checks incoming IPv4 traffic to one port. It has no outbound rules, return traffic or security groups.
- A `FLAG{…}` in this lab is the same for everyone. It earns no points by itself; your commands, results and explanation do.
- Use only the local lab on your own computer and your own AWS Academy sandbox ([ETHICS.md](../../ETHICS.md)).

## Read more

- Lab [README](../../labs/lesson10-vpc-networking/README.md) and [worksheet](../../labs/lesson10-vpc-networking/worksheet.md)
- VPC User Guide (network ACL rules, comparing security groups and network ACLs, NAT gateways)
- [SUBMISSION.md](../../SUBMISSION.md) · [course specification](../course-specification.md)
