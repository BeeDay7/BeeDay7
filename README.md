<p align="center">
  <img src="images/profile-banner.svg" width="100%" alt="Abidemi Kuburat Adedeji: AI security and cyber-deception researcher, PhD candidate in Cybersecurity and AI at the University of Ngaoundéré">
</p>

**AI Security Researcher · Application Security Engineer · PhD Candidate in Cybersecurity & AI**

I work where security and machine learning meet: testing whether AI systems hold up against adaptive attackers, and building and reviewing software so that security controls are verified, not assumed.

- Doctoral research on AI-driven cyber threats and cyber deception for autonomous systems, funded by the U.S. Army DEVCOM Army Research Laboratory (University of Ngaoundéré)
- 14 years teaching networking, cybersecurity and software engineering; Senior Lecturer and Cisco Networking Academy lead
- Co-founder and lead engineer of [ConnectHub](https://connecthub.love), a live social platform on web and Android

Based in Nigeria (UTC+1) · Open to remote roles · English, French, Yoruba, Hausa

---

### Core expertise

| Area | Focus |
|---|---|
| AI security | Adversarial robustness, evaluation integrity, data-leakage detection, generative-model risk |
| Application security | Secure code review, threat modelling, access-control testing, OWASP Top 10 |
| Security testing & QA | Automated UI, API-contract and security-control tests in CI pipelines |
| Risk & governance | NIST CSF 2.0, ISO/IEC 27001, NIST AI RMF, responsible AI |

---

### Selected work

#### [qa-automation-portfolio](https://github.com/BeeDay7/qa-automation-portfolio)
58 automated UI, API-contract and security tests for three FastAPI applications, in Robot Framework with GitHub Actions. A code review of the apps found a **stored cross-site scripting flaw**, now fixed and covered by a regression test, and 20 security tests are mapped to OWASP ASVS. CI adds a dependency audit (`pip-audit`) and an OWASP ZAP baseline scan.

#### [secure-code-review-cases](https://github.com/BeeDay7/secure-code-review-cases)
Fourteen secure-code-review cases in Python and JavaScript (SQL injection, SSRF, IDOR, deserialisation, prototype pollution, XSS and more). Each case pairs vulnerable and fixed code with its CWE and OWASP category, and 39 automated tests run in GitHub Actions.

#### [paysim-fraud-artifact](https://github.com/BeeDay7/paysim-fraud-artifact)
A leakage-audited, multi-seed benchmark showing why fraud detectors score near-perfectly on PaySim, a widely used mobile-money dataset: the simulator leaves a deterministic fraud signature. With amount and type alone a model reaches PR-AUC 0.31; adding balance features takes it to 0.99996, with no label leakage involved.

#### [focuskpi-enterprise-ai-agent](https://github.com/BeeDay7/focuskpi-enterprise-ai-agent)
An LLM agent with controlled tool use: four allowlisted tools (SQL analytics, churn prediction, document retrieval), an authorization check bound to the authenticated identity rather than the request, and audit logging. 30 tests include identity-spoofing and confused-deputy cases.

#### [ids-demo-ml](https://github.com/BeeDay7/ids-demo-ml)
Rule-based and machine-learning intrusion detectors on easy and stealthy synthetic cyber-physical traffic, evaluated with PR-AUC and recall at a fixed false-alarm rate to show how ROC-AUC flatters rare-event detection.

#### [ConnectHub](https://connecthub.love)
<img src="images/connecthub.png" alt="ConnectHub home page" width="640">

A live dating and social platform on web and Android, which I co-founded and lead engineering for: real-time messaging and video calls, identity verification, subscriptions and payments, with password hashing, input validation and GDPR data export and deletion.

#### [OIBSIP: cybersecurity internship](https://github.com/BeeDay7/OIBSIP)
Nmap scanning (including diagnosing a Windows scan that returned no data), a network-threats report and a social-engineering assessment.

---

### Research

- *Optimal Deception Resource Allocation for Autonomous Cyber-Physical Systems: A Stackelberg Game with Strategic Signaling*. Under review, **Computers & Security**.
- *GADA-N: A Multi-Layer Deception Architecture for Military Cyber-Physical Mission Networks*. Major revision, **IEEE Transactions on Network and Service Management**.
- *Towards an Ethical AI Curriculum: A Pan-African, Culturally Contextualized Framework*. [arXiv:2604.27708](https://arxiv.org/abs/2604.27708)
- *Near-Perfect Fraud Detection Is a Benchmark Artifact: A Responsible Evaluation on PaySim Mobile-Money Data*. Manuscript; reproducibility artifact: [paysim-fraud-artifact](https://github.com/BeeDay7/paysim-fraud-artifact).

Research code is released after sponsor approval.

---

### Technical skills

- **Languages:** Python, Java, TypeScript/JavaScript, SQL, Bash
- **Machine learning:** PyTorch, scikit-learn, pandas, Gymnasium, Stable-Baselines3
- **Security:** Burp Suite, OWASP ZAP, Semgrep, MITRE ATT&CK, OWASP Top 10
- **Engineering:** FastAPI, Robot Framework, Selenium, Playwright, Postman, GitHub Actions, Docker, Linux

### Certifications

Google Cybersecurity Professional Certificate · Google Data Analytics Professional Certificate · Cisco Networking Academy: Ethical Hacker, CyberOps Associate, Cyber Threat Management, CCNA 1–3 (Certified Instructor) · Huawei HCIA

---

### Contact

[LinkedIn](https://www.linkedin.com/in/beeday7) · [ORCID](https://orcid.org/0009-0005-8760-8565) · adedejibdm@gmail.com
