# Exploratory Data Analysis (EDA)

## 1. Introduction

### 1.1 Project Context

The Nexus AI Support Assistant project aims to support technical support agents in identifying known product issues, retrieving relevant technical documentation, and preparing evidence-based internal recommendations.

The system uses several structured datasets and technical documentation sources to provide contextual information about customer support tickets.

### 1.2 Purpose of the EDA

The purpose of this exploratory data analysis is to understand the available datasets before developing the AI support assistant.

The analysis focuses on:

- Understanding the structure and characteristics of the available datasets.
- Exploring the distributions of relevant variables.
- Identifying relationships between datasets.
- Investigating data quality issues, including missing values and inconsistencies.
- Identifying limitations and risks that could affect the reliability of the future system.

### 1.3 Available Data Sources

The project provides the following structured datasets:

| Dataset | Description |
|---|---|
| `tickets.csv` | Historical customer support tickets |
| `clients.csv` | Customer information and contractual context |
| `known_issues.csv` | Catalogue of known product issues |
| `product_versions.csv` | Product release and support information |
| `sla_matrix.csv` | Service-level agreement targets |
| `eval_tickets.csv` | Evaluation cases for testing the future assistant |

Additionally, the project provides technical documentation in Markdown format, including installation guides, release notes, an API reference, and a common errors FAQ.

## 2. Dataset Overview

### 2.1 Dataset Inventory

An initial inventory was performed to identify the dimensions of each structured dataset.

The project contains six CSV files, comprising 79 records and 43 columns in total.

| Dataset | Records | Columns |
|---|---:|---:|
| `tickets.csv` | 20 | 10 |
| `clients.csv` | 15 | 8 |
| `known_issues.csv` | 13 | 8 |
| `product_versions.csv` | 8 | 6 |
| `sla_matrix.csv` | 15 | 5 |
| `eval_tickets.csv` | 8 | 6 |
| **Total** | **79** | **43** |

The record and column totals represent the sum across the individual datasets. The datasets contain different types of information and should not be interpreted as one combined table.

### 2.2 Dataset Descriptions and Relevance

**Tickets (`tickets.csv`)**

Contains historical customer support tickets, including ticket descriptions, severity, status, category, customer identifiers, product versions, and resolution identifiers.

This dataset represents the primary input for the support assistant's incident-analysis workflow.

**Clients (`clients.csv`)**

Contains customer information, including company details, industry, contract type, registered product version, SLA tier, and employee count.

This information provides customer and contractual context for interpreting incoming tickets.

**Known Issues (`known_issues.csv`)**

Contains a catalogue of known product issues, including affected versions, components, symptoms, workarounds, fixed versions, and severity.

This dataset can support the identification of previously documented product problems.

**Product Versions (`product_versions.csv`)**

Contains product release information, including release dates, support status, long-term support indicators, and breaking changes.

It provides the version context needed to interpret compatibility and known-issue information.

**SLA Matrix (`sla_matrix.csv`)**

Defines first-response, resolution, and escalation targets according to customer SLA tier and ticket severity.

It provides the contractual timing context for support prioritization.

**Evaluation Tickets (`eval_tickets.csv`)**

Contains predefined evaluation cases with expected categories, expected known issues, expected response content, and explanatory notes.

This dataset will be used to evaluate the assistant's ability to classify tickets, identify relevant known issues, and provide evidence-based information.

### 2.3 Initial Observations

The datasets provide complementary information that can be connected to support the analysis of incoming tickets.

The tickets dataset provides the reported problem, while the clients dataset provides customer context. Known issues and product versions provide technical context, and the SLA matrix provides contractual timing requirements.

The evaluation dataset is separate from the operational datasets and will serve as a reference for testing the future assistant.

## 3. Individual Dataset Exploration

### 3.1 Tickets Dataset

#### 3.1.1 Dataset Structure

The tickets dataset contains 20 records and 10 columns. It provides historical information about customer support requests, including customer identifiers, product versions, problem descriptions, severity, status, category, and resolution identifiers.

The dataset represents the primary source of information for the assistant's incident-analysis workflow.

#### 3.1.2 Severity Distribution

The severity distribution shows that HIGH tickets represent the largest group, with 7 records (35%), followed by MEDIUM with 6 records (30%), LOW with 4 records (20%), and CRITICAL with 3 records (15%).

Overall, 50% of the tickets are classified as HIGH or CRITICAL.

This distribution highlights the importance of prioritization and appropriate escalation mechanisms in the support workflow. However, the relatively small dataset does not allow conclusions about the severity distribution of the overall production workload.

![Tickets by severity](figures/tickets_by_severity.png)

#### 3.1.3 Ticket Status Distribution

The dataset contains 15 resolved tickets (75%) and 5 open tickets (25%).

The presence of unresolved tickets highlights the importance of distinguishing between historical cases with completed resolutions and incidents that are still being investigated.

![Tickets by status](figures/tickets_by_status.png)

#### 3.1.4 Ticket Category Distribution

The tickets are distributed across ten categories. Bug reports are the most frequent category, with 7 records, followed by performance issues with 3 records.

Other categories include questions, API, migration, integration, compatibility, configuration, security, and authentication.

The variety of categories indicates that the assistant must support different types of technical requests rather than relying on a single problem classification.

![Tickets by category](figures/tickets_by_category.png)

#### 3.1.5 Missing Resolution Identifiers

Seven tickets (35%) do not contain a `resolution_id`.

Five of these tickets are still open, while two are resolved and classified as questions.

The missing identifiers in open tickets may be explained by the absence of a completed resolution. The two resolved questions may have been answered without being associated with a known issue.

These findings indicate that a missing resolution identifier should not automatically be interpreted as a data-quality error.

A particularly important case is TK-014, a CRITICAL security ticket that remains open and has no resolution identifier. This case highlights the need for human escalation and cautious handling of incidents where no confirmed resolution is available.

**Data handling decision:** Missing resolution identifiers will be preserved. The assistant must not infer a confirmed solution solely from the absence of a resolution identifier.

#### 3.1.6 Implications for the AI Support Assistant

The ticket exploration identifies several requirements for the future assistant:

- Severity and status should be considered when analysing incoming tickets.
- Ticket categories can help organize the investigation and guide documentation retrieval.
- Historical ticket information should be used as supporting context, not as unquestionable evidence.
- Open incidents without confirmed resolutions should be handled cautiously.
- Critical security incidents should retain human oversight and appropriate escalation.

These findings will inform the design of the assistant's ticket-analysis and decision-support workflow.

### 3.2 Clients Dataset

#### 3.2.1 Dataset Structure

The clients dataset contains 15 records and 8 columns. It provides customer information, including company details, industry, contract type, registered product version, SLA tier, number of employees, and onboarding date.

This dataset provides business, technical, and contractual context for interpreting incoming support tickets.

No missing values were detected in the dataset.

#### 3.2.2 Customer Distribution by SLA (Service Level Agreement) Tier

The customer distribution shows that SILVER is the most common SLA tier, with 6 customers (40%), followed by GOLD with 4 customers (26.7%), BRONZE with 3 customers (20%), and PLATINUM with 2 customers (13.3%).

This distribution highlights the different contractual service levels represented in the customer population.

The SLA tier must be distinguished from ticket severity. The applicable SLA targets depend on the combination of customer tier and ticket severity.

![Customers by SLA tier](figures/clients_by_sla_tier.png)

#### 3.2.3 Customer Distribution by Product Version

The registered product versions are distributed as follows: 3.1.0 is used by 8 customers (53.3%), 3.0.0 by 4 customers (26.7%), and 2.4.2 by 3 customers (20%).

This distribution shows that customers operate different product versions. Consequently, product-version context is important when investigating technical problems and identifying potentially affected customers.

![Customers by product version](figures/clients_by_product_version.png)

#### 3.2.4 Implications for the AI Support Assistant

The customer exploration identifies several requirements for the future assistant:

- Customer information should be retrieved using the ticket's customer identifier.
- The customer's registered product version should be considered when investigating technical problems.
- The customer's SLA tier must be combined with ticket severity to identify the applicable SLA targets.
- Differences between the customer-registered product version and the ticket-reported version should be flagged for verification rather than silently resolved.

These findings establish the importance of customer context in the assistant's ticket-analysis and prioritization workflow.

### 3.3 Known Issues Dataset

#### 3.3.1 Dataset Structure and Data Quality

The `known_issues.csv` dataset contains 13 records and 8 columns describing previously identified issues in the Nexus Platform.

The dataset includes issue identifiers, affected product versions, components, titles, symptoms, workarounds, fixed versions, and severity levels.

All 13 records contain complete information, with no missing values detected.

All columns are initially stored as strings. The `affected_versions` column requires particular attention because it contains multiple product versions in a single field, separated by the `|` character.

#### 3.3.2 Distribution by Severity

The severity distribution is:

- HIGH: 5 issues (38.5%)
- MEDIUM: 4 issues (30.8%)
- LOW: 2 issues (15.4%)
- CRITICAL: 2 issues (15.4%)

HIGH is the most frequent severity category. Seven of the 13 known issues are classified as HIGH or CRITICAL.

This indicates that the catalogue includes several potentially serious technical problems. However, this distribution describes the known-issue catalogue and should not be interpreted as the severity distribution of all incoming support tickets.

![Known issues by severity](figures/known_issues_by_severity.png)

#### 3.3.3 Distribution by Component

The distribution across product components is:

- API: 2 issues
- Authentication (auth): 2 issues
- Export: 1 issue
- SDK: 1 issue
- Core: 1 issue
- Notifications: 1 issue
- Frontend: 1 issue
- Migration: 1 issue
- Forms: 1 issue
- Backup: 1 issue
- Webhooks: 1 issue

API and authentication are the components with the highest number of documented issues. The remaining issues are distributed across nine other components.

This suggests that the support assistant should be capable of searching across all product components rather than focusing exclusively on the most frequently represented ones.

![Known issues by component](figures/known_issues_by_component.png)

#### 3.3.4 Affected Product Versions

The `affected_versions` field contains one or more product versions associated with each known issue.

Counting each version occurrence across the catalogue gives:

| Product version | Number of associated issues |
|---|---:|
| 2.3.5 | 2 |
| 2.4.0 | 4 |
| 2.4.2 | 4 |
| 3.0.0 | 7 |
| 3.0.1 | 1 |
| 3.1.0 | 6 |

Version 3.0.0 appears in the largest number of issue records, followed by version 3.1.0.

These counts represent issue-version associations, not necessarily the number of unique problems experienced by customers.

The `fixed_in_version` field provides additional information about the release in which an issue was corrected. It must be interpreted separately from `affected_versions`.

For example, KI-007 affects versions 3.0.0 and 3.1.0 and is fixed in version 3.1.1.

#### 3.3.5 Implications for the AI Support Assistant

The known-issue catalogue provides a structured source of technical knowledge that can support the identification and investigation of incoming support tickets.

The following capabilities are relevant:

1. **Symptom matching:** Compare ticket descriptions with the titles and symptoms of documented issues.
2. **Product-version validation:** Check whether the customer's product version is explicitly included in the affected versions of a candidate issue.
3. **Workaround retrieval:** Retrieve the documented workaround associated with a relevant issue.
4. **Fix awareness:** Check the fixed version and relevant release notes before suggesting a workaround.

A critical distinction must be maintained between a symptom-based match and a version-confirmed match. A similar symptom alone does not establish that a known issue affects the customer's installed version.

The assistant should communicate uncertainty when the evidence is incomplete or contradictory and should not present a candidate issue as a confirmed diagnosis without sufficient supporting information.

### 3.4 Product Versions Dataset

#### 3.4.1 Dataset Structure and Data Quality

The `product_versions.csv` dataset contains 8 records and 6 columns describing the Nexus Platform product releases.

The dataset includes version identifiers, version names, release dates, lifecycle statuses, Long-Term Support (LTS) indicators, and information about breaking changes.

No missing values were detected.

The `lts` and `breaking_changes` columns are Boolean fields, while the remaining columns are initially stored as strings. The `release_date` column can be converted to a datetime type when performing date-based analysis.

#### 3.4.2 Distribution by Lifecycle Status

The distribution of product versions by lifecycle status is:

- End of life: 2 versions
- Supported: 2 versions
- Current: 2 versions
- Maintenance only: 1 version
- Beta: 1 version

The catalogue contains versions at different stages of the product lifecycle, ranging from end-of-life releases to current and beta releases.

This information is relevant to support decisions because the assistant should distinguish between supported and end-of-life versions when presenting technical recommendations.

![Product versions by lifecycle status](figures/product_versions_by_status.png)

#### 3.4.3 Long-Term Support (LTS) Distribution

Two versions (25%) are marked as LTS, while six versions (75%) are not.

LTS classification provides useful information about the intended support lifecycle of a release. However, the dataset does not specify exact support end dates or contractual support obligations.

![LTS distribution](figures/product_versions_lts.png)

#### 3.4.4 Breaking Changes Distribution

Three versions (37.5%) are marked as introducing breaking changes, while five versions (62.5%) are not.

Breaking changes can affect compatibility with existing integrations, configurations, or application behavior. Consequently, upgrade recommendations should consider the release notes and potential compatibility implications.

![Product versions with breaking changes](figures/product_versions_breaking_changes.png)

#### 3.4.5 Release Timeline

The release history ranges from version 2.3.5, released on 15 March 2023, to version 3.2.0-beta, released on 1 April 2024.

The 2.x releases in the catalogue are classified as either end-of-life or maintenance-only. Versions 3.1.0 and 3.1.1 are classified as current, while 3.2.0-beta is classified as a beta release.

The distinction between beta and stable releases should be preserved when interpreting version information.

#### 3.4.6 Implications for the AI Support Assistant

The product-version catalogue provides essential context for interpreting technical issues and preparing support recommendations.

The assistant should use this information to:

1. Identify the lifecycle status of a customer's installed product version.
2. Check whether the version is classified as LTS.
3. Identify releases associated with breaking changes.
4. Compare the installed version with the `fixed_in_version` value of a known issue.
5. Consult release notes before presenting upgrade-related recommendations.

A newer release should not automatically be recommended simply because it fixes a known issue. Potential breaking changes and compatibility implications must be considered, with final upgrade decisions remaining under human control.

### 3.5 SLA Matrix Dataset

#### 3.5.1 Dataset Structure and Data Quality

The `sla_matrix.csv` dataset contains 15 records and 5 columns defining service-level targets for different customer SLA tiers and ticket severity levels.

The columns are:

- `sla_tier`: Customer contractual service tier.
- `severity`: Ticket severity.
- `first_response_hours`: Target time for the initial response.
- `resolution_target_hours`: Target time for resolving the issue.
- `escalation_hours`: Time threshold associated with escalation.

No missing values or duplicate SLA tier/severity combinations were detected.

There are four SLA tiers (BRONZE, SILVER, GOLD, and PLATINUM) and four severity levels (LOW, MEDIUM, HIGH, and CRITICAL), resulting in 16 possible combinations.

However, only 15 combinations are defined in the dataset. The BRONZE + CRITICAL combination is missing.

#### 3.5.2 First-Response Targets

First-response targets vary according to both customer SLA tier and ticket severity.

PLATINUM customers have the shortest first-response targets, followed by GOLD, SILVER, and BRONZE.

For HIGH-severity tickets, the first-response targets are:

- BRONZE: 8 hours
- SILVER: 4 hours
- GOLD: 2 hours
- PLATINUM: 1 hour

This demonstrates that ticket severity alone does not determine the first-response target. Customer SLA tier must also be considered.

![First-response targets](figures/first_response_targets.png)

#### 3.5.3 Resolution Targets

Resolution targets are separate from first-response targets and also depend on customer SLA tier and ticket severity.

For example, a PLATINUM customer with a HIGH-severity ticket has a first-response target of 1 hour and a resolution target of 4 hours.

The assistant must retrieve and present these metrics separately to avoid confusing an initial response commitment with a resolution commitment.

![Resolution targets](figures/resolution_targets.png)

#### 3.5.4 Escalation Targets

Escalation thresholds represent a third independent SLA metric.

For example, a PLATINUM customer with a HIGH-severity ticket has an escalation target of 2 hours.

The escalation target must not be confused with either the first-response or resolution target.

![Escalation targets](figures/escalation_targets.png)

#### 3.5.5 Missing SLA Combination

The dataset does not define a target for the BRONZE + CRITICAL combination.

This is a missing business-rule combination rather than a missing value within an existing record.

The assistant must not estimate the missing target, use another SLA tier as a substitute, or interpret the missing combination as a zero-hour target.

Instead, it should flag the missing definition and request human review.

#### 3.5.6 Implications for the AI Support Assistant

The SLA matrix provides structured information that can be retrieved deterministically when processing support tickets.

The assistant should:

1. Identify the customer's SLA tier using the customer record.
2. Determine the ticket severity.
3. Retrieve the corresponding first-response, resolution, and escalation targets.
4. Present each target separately and clearly.
5. Flag undefined SLA combinations for human review.

The matrix provides target durations but does not contain sufficient timestamp or business-calendar information to calculate actual SLA breaches.

Consequently, the current MVP should retrieve and present contractual targets rather than claim that a ticket is overdue.

### 3.6 Evaluation Tickets Dataset (`eval_tickets.csv`)

#### 3.6.1 Dataset Overview

The evaluation dataset contains 8 test cases and 6 columns. Each case describes a support request and defines the expected ticket category, expected known-issue match (if applicable), and keywords or phrases expected in the assistant's response.

The dataset will be used to evaluate the behaviour of the Nexus AI Support Assistant during development.

| Attribute | Value |
|---|---:|
| Number of records | 8 |
| Number of columns | 6 |
| Missing values | 2 |
| Missing-value column | `expected_known_issue` |

All columns are complete except `expected_known_issue`, which contains two missing values. These missing values are intentional: they indicate evaluation cases for which no known-issue match is expected.

#### 3.6.2 Expected Ticket Categories

![Evaluation Cases by Expected Category](figures/evaluation_by_category.png)

The evaluation dataset contains four categories:

- Bug: 4 cases (50%)
- Question: 2 cases (25%)
- Performance: 1 case (12.5%)
- Integration: 1 case (12.5%)

Bug reports represent the largest category. The dataset also includes questions, performance problems and integration issues, allowing the assistant to be tested on different types of support requests.

However, the dataset is small and does not provide balanced coverage of all possible ticket categories.

#### 3.6.3 Expected Known-Issue Matches

![Evaluation Cases by Expected Known-Issue Match](figures/evaluation_by_known_issue.png)

The evaluation set contains:

- 6 cases (75%) with an expected known-issue match.
- 2 cases (25%) without an expected known-issue match.

The two cases without an expected known issue serve different purposes:

- EVAL-002 tests whether the assistant can answer a technical question using documentation without incorrectly identifying it as a known bug.
- EVAL-006 tests whether the assistant can recognize an issue that is not present in the known-issues catalogue and avoid inventing a match.

The second case is particularly important for testing the assistant's ability to abstain from unsupported conclusions and recommend further investigation when necessary.

#### 3.6.4 Evaluation Implications

The evaluation dataset establishes an initial basis for testing five important capabilities:

1. Correct classification of incoming support requests.
2. Retrieval of relevant known issues.
3. Consideration of product-version compatibility.
4. Retrieval of relevant technical documentation.
5. Appropriate abstention when no supported known-issue match exists.

The `expected_response_contains` column provides keywords and phrases that can be used for initial automated checks. However, keyword matching alone cannot establish the technical correctness, completeness or safety of a response.

Given its limited size of eight cases, this dataset should be considered an initial evaluation set rather than a statistically representative benchmark. Additional test cases should be developed to cover ambiguous requests, version mismatches, critical incidents and unsupported or contradictory information.

- Six cases are associated with known issues: KI-007, KI-003, KI-005, KI-009, KI-014, and KI-002.
- EVAL-008 demonstrates that a question can have an associated known issue. Ticket classification and known-issue detection must therefore be evaluated separately.

## 4. Cross-Dataset Relationships and Data Quality

### 4.1 Relationship Between Tickets and Clients

#### 4.1.1 Customer Matching

The `tickets.csv` and `clients.csv` datasets were connected using the shared `client_id` column.

A left merge was performed using the ticket dataset as the left-hand dataset.

The matching results show that all 20 tickets have a corresponding customer record:

| Matching result | Number of tickets |
|---|---:|
| Both datasets | 20 |
| Tickets without a matching customer | 0 |

This confirms that every ticket in the historical dataset can be associated with an existing customer record.

Consequently, customer information such as the registered product version and SLA tier can be retrieved using the ticket's `client_id`.

#### 4.1.2 Product-Version Consistency

The comparison between the product version reported in each ticket and the version registered in the corresponding customer record identified four discrepancies.

| Ticket ID | Customer | Ticket-reported version | Customer-registered version |
|---|---|---|---|
| TK-004 | DataVision SAS | 2.4.2 | 3.0.0 |
| TK-007 | Syntex Industries | 2.4.2 | 3.1.0 |
| TK-017 | Nexara Consulting | 3.1.0 | 3.0.0 |
| TK-020 | TechNomad | 3.1.0 | 2.4.2 |

The results indicate that:

- 16 tickets (80%) have matching product versions.
- 4 tickets (20%) contain product-version discrepancies.

These inconsistencies are important because known issues are associated with specific affected product versions. Selecting an incorrect version could lead to an incorrect diagnosis or an irrelevant workaround.

**Data handling decision:** When the ticket-reported version differs from the customer-registered version, the assistant should flag the discrepancy and request verification. It must not silently select one version as authoritative.

#### 4.1.3 Ticket Distribution by Customer SLA Tier

After connecting the tickets with the customer records, the distribution of tickets by SLA tier was:

| SLA tier | Number of tickets | Percentage |
|---|---:|---:|
| SILVER | 10 | 50% |
| GOLD | 5 | 25% |
| BRONZE | 3 | 15% |
| PLATINUM | 2 | 10% |

SILVER customers account for half of the historical tickets in this dataset.

The customer SLA tier is an important attribute for the support assistant because it must be combined with ticket severity to retrieve the correct first-response, resolution, and escalation targets from the SLA matrix.

These distributions describe the available historical sample and should not be interpreted as evidence of actual SLA performance or breach rates.

#### 4.1.4 Implications for the AI Support Assistant

The relationship analysis identifies three important requirements:

1. **Customer context retrieval:** The assistant should use `client_id` to retrieve the corresponding customer information.
2. **Product-version validation:** Ticket-reported and customer-registered product versions should be compared before searching for known issues.
3. **SLA context retrieval:** The customer's SLA tier should be combined with ticket severity to retrieve the applicable contractual targets.

Product-version discrepancies must be treated as data requiring verification rather than automatically corrected values.

These checks will help prevent incorrect technical recommendations and inappropriate SLA prioritization.

### 4.2 Relationship Between Known Issues and Product Versions

The `known_issues.csv` and `product_versions.csv` datasets are related through two fields:

- `affected_versions`: the product versions in which a known issue can occur.
- `fixed_in_version`: the product release in which the issue is reported as fixed.

The `affected_versions` field contains multiple versions separated by the pipe (`|`) character. These values were expanded into individual records to facilitate validation against the product-version catalogue.

#### 4.2.1 Version Reference Validation

The validation script checked whether every affected version and every fixed version listed in `known_issues.csv` exists in `product_versions.csv`.

Results:

- All affected-version references were found in the product-version catalogue.
- All fixed-version references were found in the product-version catalogue.
- No invalid version references were detected.

The expanded dataset contains 26 issue-version associations across 13 known issues.

#### 4.2.2 Interpretation

The validation confirms referential consistency between the known-issues dataset and the product-version catalogue.

For example, KI-007 affects versions 3.0.0 and 3.1.0 and is reported as fixed in version 3.1.1. Therefore, a ticket reporting symptoms associated with KI-007 on version 3.1.0 is consistent with the known-issue record.

The distinction between affected and fixed versions is important. A version listed under `affected_versions` indicates where the issue can occur, whereas `fixed_in_version` identifies the release in which the issue is reported as fixed.

#### 4.2.3 Implications for the AI Support Assistant

The assistant should use product-version information when identifying potential known issues.

A potential match should consider:

1. Whether the ticket description is consistent with the known issue's symptoms.
2. Whether the ticket's product version appears in the issue's `affected_versions`.
3. Whether the product version is at or beyond the issue's `fixed_in_version`.

A symptom match alone should not be treated as confirmation. Similarly, a version match alone does not establish that the ticket describes that issue.

The current validation checks reference consistency only. It does not independently verify the technical correctness of issue descriptions or fixes.

### 4.3 Relationship Between Tickets and Known Issues

The `explore_relationships.py` script combines information from three datasets:

- `tickets.csv`
- `known_issues.csv`
- `product_versions.csv`

#### 4.3.1 Joining Tickets with Known Issues

The first join connects the `resolution_id` field in the tickets dataset with the `issue_id` field in the known-issues dataset.

A left join is used to preserve all ticket records, including those without a corresponding known-issue association.

The resulting dataset includes information such as the known issue title, symptoms, workaround, and severity.

The combined dataset contains 20 ticket records.

#### 4.3.2 Joining with Product Versions

The second join connects the ticket's `product_version` field with the `version_name` field in the product-version catalogue.

This adds product release information, including lifecycle status, LTS status, and breaking-change information.

#### 4.3.3 Tickets Without an Existing Known-Issue Association

Seven tickets have no matching known-issue record through the existing `resolution_id` field:

- TK-004
- TK-005
- TK-008
- TK-012
- TK-014
- TK-017
- TK-020

Five of these tickets are open, while two are resolved questions.

TK-014 is particularly important because it is an open, critical-severity security ticket. It should be escalated for human review rather than treated as a routine support case.

The absence of an existing association does not establish that no corresponding known issue exists. It only indicates that no matching issue ID was found through the current join.

#### 4.3.4 Limitations and Implications for the AI Support Assistant

The current script retrieves existing ticket-to-issue associations. It does not independently identify known issues by comparing ticket descriptions with documented symptoms.

It also does not verify whether the ticket's product version is included in the associated issue's `affected_versions` field.

These are important limitations for the proposed assistant.

Future issue detection should consider:

1. Similarity between the ticket description and known-issue symptoms.
2. Compatibility between the ticket's product version and the issue's affected versions.
3. The issue's documented workaround and fixed version.
4. Whether the available evidence is sufficient to recommend a potential match.

A potential match should not automatically be treated as a confirmed diagnosis. Cases with insufficient or contradictory evidence should be flagged for human review.
