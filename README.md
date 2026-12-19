# Hi, I'm Kabilesh S 👋

### Aspiring AWS & DevOps Engineer | Cloud Infrastructure | Infrastructure as Code | CI/CD

I'm currently building practical cloud and DevOps skills through a **3-month AWS & DevOps course** and hands-on project work. My focus is on secure AWS deployments, infrastructure automation, repeatable CI/CD, observability, and cost-aware operations.

- 🎯 **Target roles:** Junior DevOps Engineer · AWS Cloud Support Engineer · Junior SRE
- 📍 **Location preference:** Chennai, India · Open to suitable remote/hybrid opportunities
- 🚀 **Flagship project:** ShopPulse-Ops
- 📚 **Currently learning:** AWS, Terraform, container workflows, and GitHub Actions with OIDC

---

## 🛠️ Skills & Tools

| Area | Technologies / Focus |
|---|---|
| Cloud & identity | AWS, IAM, Amazon ECS, Amazon ECR |
| Infrastructure as Code | Terraform |
| Containers & CI/CD | Docker, ECS Fargate, GitHub Actions |
| Secure automation | GitHub Actions OIDC, short-lived AWS credentials, least-privilege IAM |
| Observability & FinOps | Amazon CloudWatch, alarms, cost analysis, teardown scripts |
| Engineering practices | Deployment documentation, rollback drills, infrastructure cleanup |

*These are technologies and practices I'm learning and applying in projects; I'm continuing to build depth through implementation.*

---

## ⭐ Featured Project: ShopPulse-Ops

**A hands-on AWS & DevOps project focused on deploying and operating a containerized application with repeatable infrastructure and secure automation.**

### Architecture at a glance

\`\`\`text
GitHub Repository
       |
       v
GitHub Actions CI/CD
       |
       | OIDC role assumption
       v
AWS IAM (temporary credentials)
       |
       v
Amazon ECR  --->  Amazon ECS Fargate
                         |
                         v
                 CloudWatch Alarms
\`\`\`

### What I'm building and practising

- **Infrastructure as Code:** Provision AWS resources using Terraform.
- **Container delivery:** Build and publish container images to Amazon ECR, then deploy to ECS Fargate.
- **Secure CI/CD:** Use GitHub Actions OIDC to obtain short-lived AWS credentials instead of storing long-lived AWS access keys in GitHub secrets.
- **Monitoring:** Configure CloudWatch alarms to improve visibility into service health.
- **Operational readiness:** Practise deployment verification and rollback drills.
- **Cost discipline:** Maintain teardown scripts and document cleanup steps to avoid leaving unnecessary cloud resources running.

> Project status: learning / hands-on build. I'll update this section as implementation, testing, and documentation are completed.

---

## 📖 How I Document Work

I aim to make projects reproducible and understandable—not just demonstrate that something ran once.

- Architecture diagrams and infrastructure flow
- Prerequisites, setup instructions, and deployment steps
- CI/CD workflow explanation and required permissions
- IAM and OIDC trust configuration notes
- Monitoring, troubleshooting, and rollback runbooks
- Cost considerations and safe resource teardown instructions
- Known limitations and follow-up improvements

---

## 🔍 Repository Quality Checklist

For my cloud and DevOps repositories, I use this checklist before calling a project presentable:

- [ ] No AWS keys, tokens, passwords, \`.env\` files, or other secrets committed
- [ ] Terraform state and sensitive files excluded from Git
- [ ] \`.gitignore\` and example configuration files are safe and clear
- [ ] IAM permissions follow least privilege
- [ ] GitHub Actions permissions are minimal and OIDC trust is scoped appropriately
- [ ] Terraform formatting and validation checks are documented or automated
- [ ] README includes architecture, prerequisites, setup, deployment, and cleanup
- [ ] Monitoring, rollback, and troubleshooting steps are documented
- [ ] Commit history reflects genuine, incremental project work

---

## 📌 Suggested GitHub Pins

As these repositories become available and are ready to demonstrate, my intended showcase order is:

1. **ShopPulse-Ops** — flagship end-to-end AWS & DevOps project
2. **Terraform on AWS** — reusable infrastructure modules and environment setup
3. **AWS IAM & OIDC** — secure identity and GitHub Actions federation examples
4. **Docker & CI/CD** — container build and delivery workflows
5. **AWS Monitoring** — CloudWatch dashboards, metrics, and alarms
6. **Automation Scripts** — operational helpers and safe cost-cleanup tooling

*These are showcase categories, not claims that all six repositories currently exist. I'll pin only real, reviewed repositories.*

---

## 🗓️ This Week's Suggested Commit Plan

1. \`docs: add ShopPulse-Ops architecture and deployment flow\` — explain the components and end-to-end path.
2. \`docs: document GitHub Actions OIDC and IAM trust\` — describe permissions, trust conditions, and secret-free authentication.
3. \`docs: add rollback and cost teardown runbooks\` — document verification, recovery, and cleanup; test scripts before describing them as working.

---

## 🤝 Connect

I'm interested in connecting with engineers and teams working on AWS, DevOps, cloud infrastructure, CI/CD, and reliability engineering.

- GitHub: [@Kabilshanmugam](https://github.com/Kabilshanmugam)

---

*Building, documenting, testing, and improving—one practical cloud project at a time.*