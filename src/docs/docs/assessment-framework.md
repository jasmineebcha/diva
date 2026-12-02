# DIVA Assessment Framework

Version: 0.1
Status: Proposed
Milestone: Unit 3 - Detailed System Design

## 1. Assessment Purpose

DIVA evaluates organizational digital inclusion practices beyond technical website accessibility. The framework considers how technology requirements, organizational policies, and service delivery decisions affect participation.

## 2. Assessment Dimensions

| ID | Dimension | Assessment Focus |
|---|---|---|
| D01 | Digital Accessibility | Accessibility of digital content, interfaces, and services. |
| D02 | Access and Affordability | Device requirements, internet connectivity, and financial barriers. |
| D03 | Digital Literacy and User Support | Availability of guidance, assistance, and support for users with varying digital skills. |
| D04 | Inclusive Service Delivery | Alternative participation methods, language accessibility, and inclusive service practices. |
| D05 | Privacy and Data Protection | Data collection, transparency, privacy safeguards, and unnecessary information requirements. |
| D06 | Governance and Accountability | Organizational responsibilities, policy implementation, feedback mechanisms, and ongoing improvement. |

## 3. Assessment Question Structure

Each assessment question will contain:

- Unique question identifier
- Associated assessment dimension
- Question text
- Plain-language guidance
- Permitted response options
- Supporting evidence field
- Scoring criteria
- Associated recommendation rules
- Relevant source or framework

## 4. Proposed Response and Scoring Model

| Response | Score | Interpretation |
|---|---|---|
| Implemented | 2 | The assessed practice is implemented. |
| Partially implemented | 1 | The practice exists but has identifiable limitations. |
| Not implemented | 0 | An applicable practice is absent. |
| Unknown | Excluded | Available information is insufficient to determine implementation status. |
| Not applicable | Excluded | The practice is not relevant to the assessed service. |

Each dimension score will be calculated as:

Dimension score (%) = (Total earned points / Maximum applicable scored points) x 100

Unknown and not-applicable responses will be excluded from the scoring denominator but reported separately.

If a dimension has no scorable responses, the result will be displayed as insufficient information rather than zero.

## 5. Evidence and Assessment Coverage

Supporting evidence may include descriptions of existing practices, documented policies, or fictional examples of service delivery.

Formal documentation is not the only acceptable form of evidence. A missing written policy must not automatically result in a lower implementation score.

Assessment coverage will be reported alongside dimension scores:

Coverage (%) = (Number of scored responses / Number of applicable questions) x 100

Unknown responses remain applicable questions when calculating coverage. Not-applicable responses are excluded.

If no applicable questions exist, coverage will be reported as not applicable.

## 6. Risk Identification

| Finding | Classification |
|---|---|
| Applicable practice is not implemented | Identified barrier |
| Practice is partially implemented | Improvement opportunity |
| Implementation status is unknown | Further investigation required |
| Practice is implemented | No barrier identified for this item |
| Practice is not applicable | Outside assessment scope |

These classifications describe assessment findings rather than independently verified risk severity.

## 7. Recommendation Generation

Recommendations will be generated through predefined rules associated with individual assessment questions and responses.

Recommendations should explain:

- The identified barrier or information gap
- Why the issue matters for digital inclusion
- A practical action the organization could consider

Unknown responses will generate investigation recommendations rather than confirmed barrier classifications.

## 8. Demonstration Scenario

The prototype will assess a fictional nonprofit organization offering online program registration.

Example question:

Does the organization provide an alternative registration method for individuals who cannot complete the online form?

Example response:

Partially implemented.

Example evidence:

Telephone registration is available, but information about this option is not included on the registration webpage.

Example recommendation:

Make alternative registration methods visible on the registration webpage and related promotional materials.

## 9. Framework Limitations

- Results depend on the accuracy of submitted information.
- Scores represent predefined assessment criteria rather than independently verified inclusion outcomes.
- Numerical results must be interpreted alongside evidence and assessment coverage.
- The prototype does not establish regulatory compliance.
- The framework requires further validation with organizations and service users before production deployment.

## 10. Framework References

The assessment framework draws on relevant guidance, including:

- W3C Web Content Accessibility Guidelines (WCAG) 2.2:
  https://www.w3.org/TR/WCAG22/

- ITU Facts and Figures 2024:
  https://www.itu.int/itu-d/reports/statistics/2024/

- OECD Digital Government Policy Framework:
  https://doi.org/10.1787/f64fed2a-en

DIVA's assessment dimensions and scoring methodology are proposed project-specific design decisions, not an official assessment standard issued by these organizations.
