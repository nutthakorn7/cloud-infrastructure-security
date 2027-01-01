# Cloud Infrastructure & Security

A hands-on Year-5 course (subject code **02005097**) wrapping AWS Academy's Cloud Foundations +
Cloud Security Foundations curriculum with an original AIR-Sec assessment layer. Co-taught with
Shinya Oyama. Third arm of the same preregistered study as
[`software-security`](../KOSEN69%20-%20software-security/) and
[`security-cryptography`](../KOSEN69%20-%20security-cryptography/) — same pedagogy, same
research design, structurally different course (see below).

> **Delivery:** AWS Academy modules and labs stay in its LMS; this public repo supplies the
> original local worksheets and Docker simulations referenced from Classroom. The older
> per-student flag/CTFd plan is not the delivery path for these local labs. The research impact
> of this assessment change is recorded in [course-plan.md](course-plan.md).

> ⚠️ **This repo never contains AWS Academy's official material.** The underlying curriculum
> (Cloud Foundations, Cloud Security Foundations, all guided lab instructions) is Shinya's own
> AWS Academy Educator deployment and is explicitly licensed — *"may not be reproduced or
> redistributed... without prior written permission from Amazon Web Services, Inc."* (confirmed
> from the source material itself). Everything in this repo is an **original assessment layer**
> bolted onto those lesson topics, never a copy of AWS's content. See
> [course-plan.md](course-plan.md) for exactly what that means and why.

---

## Quick start

```bash
git clone https://github.com/nutthakorn7/cloud-infrastructure-security.git
cd cloud-infrastructure-security
cd labs/lesson07-iam-policy-evaluation
cat README.md
docker compose up
```

Before each lab, run `git pull` in the course folder. If you use a GitHub fork, select **Sync
fork** on GitHub and then run `git pull` in your local copy; do not make a new fork for every
week. Public Docker labs require no personal `.env`. Their `FLAG{…}` responses are shared demo
markers. Grading uses the request/response evidence, explanation, and viva in the Classroom task.

**Base requirements:** Docker Desktop, Git. The AWS hands-on labs are guided labs inside your AWS
Academy courses (Cloud Foundations, then Cloud Security Foundations). They are separate from this
repo and are provided through Classroom. This repo only holds the assessment layer we control.

## Course at a glance

Full topic map, block assignment, and design rationale: [course-plan.md](course-plan.md).

| Lesson | Topic | Kind | Block | Status |
|---|---|---|---|---|
| 1–3 | AWS Academy Modules 1–3 (intro, security fundamentals, access) | Conceptual | 1 | ✅ built |
| 4 | EC2 / Lambda / Elastic Beanstalk (SSRF → instance-role credential theft) | Hybrid | 1 | ✅ built |
| 5 | S3 static website hosting; Lambda + SNS (public-write bucket policy) | Lab | 1 | ✅ built |
| 6 | Load balancing & auto-scaling (Denial-of-Wallet) | Hybrid | 1 | ✅ built |
| 7 | IAM policy evaluation (wildcard-principal privilege escalation) | **Lab** | 2 | ✅ built |
| 7b | CloudTrail/CloudWatch monitoring (wrong aggregation key) | Hybrid | 2 | ✅ built |
| 10 | VPC networking (NACL rule-ordering) | Hybrid | 2 | ✅ built |
| 11 | KMS envelope encryption (Audit-the-AI) | **Conceptual** | 2 | ✅ built |
| 13 | S3 versioning / lifecycle / cross-region replication (Audit-the-AI) | Conceptual | 1 | ✅ built |
| 14 | Config + Lambda auto-remediation (inverted allowlist logic) | Hybrid | 2 | ✅ built |
| 15 | Reflection (existing AWS-graded mock exams) | — | — | n/a |

Every LAB/HYBRID lesson is a real Docker vulnerable/fixed pair, independently built and
Docker-verified (`docker compose up` → `exploit.py` → both PASS lines captured for real, then torn
down). Every CONCEPTUAL lesson is a worksheet-only Audit-the-AI exercise with 3–4 personalized
variants per student, each fact-checked against AWS's own public documentation.
