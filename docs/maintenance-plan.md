# DIVA System Maintenance Plan

Milestone: Unit 7
Status: Proposed post-deployment maintenance plan

## 1. Purpose and Responsibility

This plan establishes procedures for maintaining DIVA's
reliability, usability, security and adaptability.

The prototype is maintained by the project developer.
If adopted by an organization, a designated system
maintainer should assume responsibility for maintenance
and coordinate with relevant accessibility and policy staff.

The current prototype uses fictional data and has not
been validated for production organizational deployment.

## 2. Maintenance Strategy

| Maintenance Type | Application to DIVA |
|---|---|
| Corrective | Resolve calculation errors, validation defects, database failures and interface issues |
| Adaptive | Maintain compatibility with dependencies, operating systems, accessibility standards and policy changes |
| Perfective | Improve usability, recommendation quality, reporting and framework flexibility |
| Preventive | Conduct regression testing, dependency reviews, security checks, backups and code refactoring |

## 3. Proposed Maintenance Schedule

| Frequency | Activity |
|---|---|
| Before every release | Run regression tests, dependency checks and system tests |
| Weekly during active use | Review bug reports, errors and enhancement requests |
| Monthly | Review dependencies, security advisories and performance |
| Quarterly | Review accessibility, assessment questions and recommendation rules |
| Before database changes | Create a verified database backup and test migration procedures |
| Annually | Review the framework, documentation and maintenance strategy |

Critical security issues and data integrity failures
should be addressed immediately when identified.

## 4. Change and Issue Management

GitHub Issues should be used to record bugs,
enhancement requests and maintenance tasks.

Each issue should document:

- Description and reproduction steps
- Expected and actual behaviour
- Affected application version
- Impact and priority
- Proposed resolution
- Verification evidence

Sensitive information must not be included in
public issue reports or screenshots.

## 5. Maintenance Priorities

| Priority | Example | Proposed Response |
|---|---|---|
| Critical | Data loss, security exposure or incorrect scoring affecting results | Suspend affected functionality and investigate immediately |
| High | Assessment submission or results retrieval fails | Prioritize correction before the next release |
| Medium | Usability barriers or compatibility issues | Schedule correction in the next maintenance cycle |
| Low | Cosmetic improvements and optional enhancements | Add to the development backlog |

## 6. Version and Configuration Management

DIVA uses Git and GitHub to maintain a traceable
development history.

Maintenance workflow:

1. Record the issue or enhancement request.
2. Create a dedicated feature or fix branch.
3. Implement the proposed change.
4. Add or update relevant automated tests.
5. Run the complete regression suite.
6. Review and merge the changes into develop.
7. Merge the verified milestone into main.
8. Create a version tag and release notes.

Configuration items include source code, the database
schema, question bank, test specifications, dependency
versions and Streamlit settings.

Application releases and assessment framework versions
must be managed separately. Existing framework definitions
should be preserved to support interpretation of
historical assessment results.

## 7. Backup and Recovery

The local SQLite database is excluded from Git.

Before modifying the database schema or upgrading
a deployed version, the maintainer should create
a consistent database backup.

Use SQLite-supported backup procedures or stop the
application before copying the database consistently.

Backups must be stored securely with restricted access.
Recovery procedures should be tested in an isolated
environment before restoring operational records.

If a software release introduces defects, restore a
previous verified Git release and verify database
compatibility before resuming operation.

Code rollback alone does not reverse database migrations.

Backup and recovery procedures are planned controls
and have not been tested in a production environment.

## 8. Post-Deployment Risks

| Risk | Potential Impact | Mitigation or Contingency |
|---|---|---|
| Dependency vulnerability | Security exposure | Review advisories, patch dependencies and run regression tests |
| Database corruption or loss | Lost assessment records | Maintain consistent backups and verify restoration procedures |
| Incorrect scoring or recommendation rules | Misleading assessment findings | Use versioned rules, manual verification and regression tests |
| Dependency incompatibility | Application startup or runtime failure | Pin dependencies and test upgrades in isolation |
| Accessibility regression | Users encounter new participation barriers | Repeat keyboard checks and conduct accessibility evaluations |
| Framework changes | Historical results become difficult to compare | Preserve framework versions and document methodology changes |
| Sensitive information entered by users | Privacy exposure | Maintain disclosure, minimize data collection and introduce stronger controls before production use |
| Increased system usage | Performance degradation or database contention | Monitor latency and database behaviour; evaluate infrastructure upgrades |

## 9. Maintenance Evaluation

Maintenance effectiveness should be evaluated using:

- Automated regression test pass rates
- Number and severity of unresolved defects
- Assessment processing latency
- Database persistence accuracy
- Dependency and security review findings
- Usability and accessibility feedback

The Unit 7 baseline includes 76 passing automated
tests and mean backend processing latency of 6.755 ms.

These measurements provide a reference for subsequent
maintenance reviews rather than guarantees of
production performance.

## 10. Documentation Requirements

Maintain the following project artifacts:

- Application release notes and change history
- System requirements and verification records
- Test reports and benchmark results
- Deployment and configuration instructions
- Database schema and framework definitions
- Known limitations and future development priorities

Documentation should be reviewed whenever changes
affect system behaviour, configuration or assessment
interpretation.
