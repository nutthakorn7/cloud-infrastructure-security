# Lesson Plan — Local 03: S3 static website policy, with Lambda and SNS notifications

This is the short plan: what the lesson covers, when, and what to hand in. The instructor keeps the
detailed teaching plan offline. AWS Academy material is not copied here.

| Item | Plan |
|---|---|
| Course | Cloud Infrastructure and Security (02005097) |
| Lab folder | [`labs/lesson05-s3-static-site-lambda-sns`](../../labs/lesson05-s3-static-site-lambda-sns/) |
| First, in AWS Academy | Week 05: Cloud Foundations Module 6 (Lambda, Elastic Beanstalk). Week 06: Module 7 (storage) and the AWS EBS lab |
| When | Weeks 05–06 (the local lab is in Week 06) |
| Time for the local work | 45–60 minutes |
| Rooms | C5R1 does Part 1 · C5R2 does Part 2 |
| Points | 7 (Technical 6 / Interdisciplinary 1), out of the 60 Local points |
| Due | As shown in Classroom. Late work: see [SUBMISSION.md](../../SUBMISSION.md). |
| Hand in | Local03 Answer Sheet copy in Classroom, then **Turn in** (no PDF) |
| Course outcomes | CLO2, CLO3 |
| Slides | [Week 05 deck](../../slides/weekly-bridges/output/Week05_Cloud_Course_Bridge.pptx) · [Week 06 deck](../../slides/weekly-bridges/output/Week06_Cloud_Course_Bridge.pptx) |

## What you practise

- Read a bucket policy and say who can do what.
- Explain what least privilege means for a public website bucket.
- Test a vulnerable and a fixed bucket policy, and check that the website still works.
- Explain what Lambda, an SNS topic and an email subscription each do.
- Check an AI-made policy before you trust it.

## Before you start

- Finish the Week 05 activities and the Week 06 AWS EBS lab.
- Part 2 only: Docker Desktop works and your copy of the repo is up to date.

## Time plan

| Time | Part 1 | Part 2 |
|---|---|---|
| 10 min | Question 1 | Start both apps (`:8105` and `:8106`) |
| 10 min | Question 2 | Read the homepage on both apps first |
| 20 min | Questions 3 and 4 | 2a: README Step-by-step, vulnerable app, then fixed app |
| 15 min | Question 5 | 2b: check the AI policy; 2c in plain words |

Do only the Part for your room. The times are a guide.

## What to hand in

| Task | What you write |
|---|---|
| Part 1 | Five short answers |
| 2a | Your request, the responses of both apps, and the homepage before and after |
| 2b | The flaw in the policy and what the policy really allows |
| 2c | 3–4 short sentences in plain words |

Use your own words, in Thai or English, and say if you used AI.

## Keep in mind

- The bucket in this lab is a small list in memory. Restart the app to get the first homepage back.
- The lab does not include S3 Block Public Access, conditions or explicit Deny. Real S3 has more controls.
- Lambda and SNS are not in the Docker lab.
- Never send these requests to a real bucket.
- A `FLAG{…}` in this lab is the same for everyone. It earns no points by itself; your commands, results and explanation do.
- Use only the local lab on your own computer and your own AWS Academy sandbox ([ETHICS.md](../../ETHICS.md)).

## Read more

- Lab [README](../../labs/lesson05-s3-static-site-lambda-sns/README.md) and [worksheet](../../labs/lesson05-s3-static-site-lambda-sns/worksheet.md)
- S3 documentation (static website hosting, bucket policy examples); SNS and Lambda documentation
- [SUBMISSION.md](../../SUBMISSION.md) · [course specification](../course-specification.md)
