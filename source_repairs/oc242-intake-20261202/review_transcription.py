"""AI visual transcription corrections, 2026-12-02. Not independent review.
Original OCR remains in ocr.json; all 22 rendered source pages were inspected.
No economic/legal inconsistencies in the original are silently reconciled.
"""
import json,re,hashlib
from pathlib import Path
root=Path(__file__).parent
raw=json.loads((root/'ocr.json').read_text(encoding='utf-8-sig'))
pages={p['page']:p['text'] for p in raw}
starts={1:'1 lth November',5:'1. Preamble',6:'c) Participation',7:'6. Scheme',8:'Incentive Structure',9:'c) 30%',10:'In the event',11:'c) After',12:'• NPCI reserves',19:'Annexure Ill:'}
for n,start in starts.items():
 t=pages[n][pages[n].index(start):]
 t=re.split(r'\n(?:Together|WeBui[Il]d)',t)[0]
 t=re.sub(r'\n\d{1,2}$','',t)
 pages[n]=t
fixes={
1:[('1 lth November','11th November'),('NPCI/UPUOC','NPCI/UPI/OC'),('Ladakh}', 'Ladakh,')],
5:[('Tier-I','Tier-1'),('up to lakh','up to ₹40 lakh'),('Small Mercha\nnts")}', 'Small Merchants"),'),('Indials',"India's"),('witl','will')],
6:[('shall acceptance of and','shall constitute participation, acceptance of and'),('NPCi','NPCI'),('and} if','and, if'),('Centrai','Central'),('Tier-I','Tier-1'),('Sha" classify','shall classify'),('"NeW\'','"New"'),('Limited to small merchants covered under notified Central Government\nd) Tier-1 and Tier-2 centres\nSchemes','d) Tier-1 and Tier-2 centres - Limited to small merchants covered under notified Central Government Schemes')],
9:[('SmåffTerc%anfs.','Small Merchants.'),('API): Payment Aggregators that\nMerchant Geocode Reporting through Acquiring Banks (RespAuth','Merchant Geocode Reporting through Acquiring Banks (RespAuth API): Payment Aggregators that')],
10:[('populate and values','populate and transmit the above-mentioned values'),('RBII','RBI'),('utlisation','utilisation'),('NPCi','NPCI')],
11:[("WrfåfLZfffs%enCamount and NPCl's","final adjustment amount and NPCI’s"),('report}','report,')],
12:[('ana guidelines In accor%nce','and guidelines in accordance')],
19:[('Annexure Ill:','Annexure III:'),('IOOIA, B Wlng','1001A, B Wing'),('(BKC))','(BKC),'),('Sir I Madam','Sir / Madam'),('l, [Name]','I, [Name]')]
}
for n, pairs in fixes.items():
 for before,after in pairs:
  assert before in pages[n],(n,before)
  pages[n]=pages[n].replace(before,after)
pages[2]='''Annexure V1.0 to NPCI/UPI/OC-242/2026-27

# UPI Vyapaar Saksham Scheme
Promoting UPI Acceptance among Small Merchants
'''
pages[3]='''# Table of Contents

| Section | Printed page |
| --- | --- |
| 1. Preamble | 4 |
| 2. Scheme Objective | 4 |
| 3. Fund Structure and Corpus | 4 |
| 4. Guiding Principles | 5 |
| 5. Scope and Coverage | 5 |
| 5.1 Eligible Merchants | 5 |
| 5.2 Target Geographies | 5 |
| 6. Scheme Components and Incentives | 6 |
| 6.1 Component A: New Small Merchant Onboarding (30% of Fund) | 6 |
| Eligibility | 6 |
| Incentive Structure | 6 |
| 6.2 Component B: Transaction Growth Incentive for Small Merchants (50% of Fund) | 6 |
| Eligibility | 6 |
| Incentive Structure | 7 |
| 6.3 Component C: Incremental Growth Incentive – Targeted Geographies (20% of Fund) | 7 |
| Eligibility | 7 |
| Incentive Structure | 7 |
| 6.4 Summary of Incentive Structure | 7 |
| 7. Expected Scheme Outcomes | 7 |
| 8. Applicable Taxes | 8 |
| 9. Deployment Details Submission Requirement | 8 |
| 10. Governance and Oversight | 9 |
| 10.1 Functions of the UPI and Services Steering Committee | 9 |
| 10.2 Validation Requirements | 9 |
| 10.3 Adjustment Framework | 9 |
| 11. Fund Management and Settlement | 10 |
| 12. Monitoring and Reporting | 10 |
| 13. Compliance and Disqualification | 10 |
| 14. Grievance & Dispute Resolution | 11 |
| Annexures | 12 |
| Annexure I: Definitions | 12 |
| Annexure II: Claim Submission Format | 13 |
| File 1 – Merchant Details: Details of merchant acquired / on-boarded by Acquiring Bank | 13 |
| File 2: Payment touch point details: Payment acceptance infrastructure deployed by the merchant acquired / on-boarded by Acquiring Bank | 15 |
'''
pages[4]='''# Table of Contents (continued)

| Section | Printed page |
| --- | --- |
| Table A | 16 |
| Annexure III: Self-Declaration Format | 18 |
| Annexure IV: Illustrative Examples | 19 |
| Example 1: New Merchant Onboarding (Component A) | 19 |
| Example 2: Transaction Growth (Component B) | 19 |
| Example 3: Incremental Growth (Component C) | 19 |
| Annexure V: Timeline and Milestones | 20 |
| Annexure VI: Fraud & Risk Control Framework | 20 |
| Annexure VII: Grievance & Dispute Resolution | 20 |
| Annexure VIII: RACI | 21 |
'''
pages[7]='''## 6. Scheme Components and Incentives
The Scheme comprises two broad components:
a) New Merchant Onboarding through Infrastructure Deployment, and
b) Transaction Growth incentives for Small Merchants. The fund allocation across components shall be as follows:
- Component A (New Small Merchant Onboarding): 30% of the total fund;
- Component B (Transaction Growth Incentive for Small Merchants): 50% of the total fund; and
- Component C (Incremental Growth - Targeted Geographies): 20% of the total fund.

### 6.1 Component A: New Small Merchant Onboarding (30% of Fund)
This component is for purpose of deployment of acceptance infrastructure to onboard New Small Merchants onto the UPI ecosystem.

Eligibility
a) Merchant must be a new Small Merchant onboarded during the Scheme period;
b) Merchant must be located in Targeted Geographies and/or covered under a notified Central Government scheme;
c) Minimum 25 Eligible Transactions in any 2 months of each quarter;
d) Minimum transaction value of ₹5,000 per month from the Small Merchant; and
e) Merchant must not have been previously onboarded under this Scheme or any other subsidy scheme for the same infrastructure.

Incentive Structure:
The following incentive structure shall be applicable for Component A (New Small Merchant Onboarding).

| Infrastructure Type | Incentive Amount |
| --- | --- |
| Physical QR Code | ₹300 per QR code |
| Soundbox Device | ₹750 per device |

### 6.2 Component B: Transaction Growth Incentive for Small Merchants (50% of Fund)
This component is for purpose of sustained usage and growth in digital payment transactions among Existing and New Small Merchants.
Eligibility
a) Eligible transactions undertaken by existing and new Small Merchants, including Person-to-Person Merchant (P2PM) transactions;
b) Acquiring Bank must maintain minimum 5% Quarter-on-Quarter (QoQ) transaction volume growth of eligible Small Merchants;
'''
pages[8]=pages[8].split('6.4 Summary')[0].replace('ALWAYS\nFORWARD\n','')+'''## 6.4 Summary of Incentive Structure

| Component | Fund Share | Eligibility | Incentive |
| --- | --- | --- | --- |
| A: New Merchant Onboarding | 30% | Minimum 25 Eligible Transactions in 2/3 months; Minimum ₹5,000/month; Targeted Geographies or notified Central Government Schemes | QR: ₹300/unit; Soundbox: ₹750/unit |
| B: Transaction Growth | 50% | Minimum 5% Quarter-on-Quarter (QoQ) growth in Eligible Transaction volume | 0.03% of aggregate transaction value (+50% for Targeted Geographies) |
| C: Incremental Growth | 20% | Incremental value of Eligible Transactions in the Targeted Geographies compared to the previous quarter | 0.20% of incremental transaction value (over and above Component B) |

## 7. Expected Scheme Outcomes
The Scheme is expected to achieve the following annual outcomes:
a) 6 to 10 million new Physical QR code deployments per annum;
b) 0.5 to 1 million new Soundbox devices deployed per annum; and
'''
pages[13]='''# Annexures
## Annexure I: Definitions

| Term | Definition |
| --- | --- |
| Acquiring Bank | A Bank that onboards / signs a Small Merchant and facilitates the collection of payments for such Small Merchant by enabling acceptance of UPI transactions through QR and Soundbox. In the context of UPI, the Acquiring Bank refers to the Payee PSP. |
| Small Merchant | Merchant with an annual turnover of up to ₹40 lakh during the previous financial year |
| Non-Eligible Categories for MDR Fund Contribution | 1. Industry Programs as defined in the NPCI Operating Circular # NPCI/UPI/OC No. 237/2026-27 dated 15th September 2026, as amended from time to time. 2. Capital Market transactions (Mutual Funds, Securities, Broker and dealers) |
| New Small Merchant | A Small Merchant onboarded onto the UPI payment system during the Scheme period |
| Physical QR Code | A printed static or dynamic QR code issued to a Merchant for accepting UPI payments |
| Soundbox | A merchant-facing electronic payment acceptance and notification device that provides real-time audio and/or visual confirmation of successful UPI payment transactions received by the merchant, including UPI Tap & Pay and QR Scan & Pay transactions. |
| Merchant Discount Rate (MDR) | The fee charged to Merchants for accepting UPI payments through UPI |
| Tier Classification (Tier 3 to Tier 6) | Cities and towns classified as Tier-3, Tier-4, Tier-5, and Tier-6 as per Census classification |
| Notified Central Government Scheme | Schemes such as PM SVANidhi and PM Vishwakarma, and similar schemes notified by the Central Government for inclusion under this Scheme |
| Eligible Transaction | A successfully settled UPI transaction with value ≤ ₹2,000 at a Small Merchant, including Person-to-Person Merchant (P2PM) transactions. Transactions subsequently reversed, refunded, cancelled or identified as artificial shall be excluded/recovered as applicable. The Scheme shall not reward artificial transaction splitting designed to keep transactions below ₹2,000. |
'''
pages[14]='''## Annexure II: Claim Submission Format
Acquiring Bank shall submit quarterly claims in the following format:
### i. Acquirer and claim details
| Particulars | Details |
| --- | --- |
| Name of UPI acquiring bank / Payee PSP | |
| Acquirer code | |
| Claim quarter and financial year | |
| Claim reference number and submission date | |

### ii. Component-wise claim computation
Component A: New merchant onboarding
| Particulars | Number of Units/Merchants | Amount claimed (₹) |
| --- | --- | --- |
| New merchants onboarded during the claim quarter | | |
| Physical QR codes deployed for eligible merchants | | |
| Soundbox devices deployed for eligible merchants | | |
| Merchants with at least 25 Eligible Transactions in at least 2 of the 3 months | | |
| Merchants meeting the minimum transaction value of ₹5,000 per month | | |
| Merchants in target geographies or covered under notified Government schemes | | |
| Merchants meeting all applicable eligibility conditions | | |
| Applicable incentive per eligible merchant (₹), as per Scheme | | |
| Incentive amount claimed under Component A (₹) | | |

New merchants onboarding details to be submitted in following format:
### File 1 – Merchant Details: Details of merchant acquired / on-boarded by Acquiring Bank
| Field No. | Field | Validation | Length | Mandatory (M) / Optional (O) |
| --- | --- | --- | --- | --- |
| 1 | Name of merchant | Alphabets (special characters allowed) | 100 | M |
| 2 | Merchant contact number | Numeric | 12 | M |
| 3 | Merchant e-mail id | Alphanumeric (special characters allowed) | 100 | M |
'''
pages[15]='''### File 1 – Merchant Details (continued)
| Field No. | Field | Validation | Length | Mandatory (M) / Optional (O) |
| --- | --- | --- | --- | --- |
| 4 | Merchant id | Alphanumeric (Special characters allowed) | 14 | M |
| 5 | Operation | Insert-I Update-U Delete-D | 1 | M |
| 6 | Category of merchant (Merchant category code - code to identify the type of business in which a merchant is engaged) | Number (as per directory) | 4 | M |
| 7 | Merchant type (Small merchant (with turnover up to 40 lakh during the previous financial year) | Code Small-S | 1 | M |
| 8 | Merchant / Payment Aggregator present (Y/N) | Code Yes-Y No-N | 1 | M |
| 9 | If Merchant / Payment Aggregator = Yes; Name | Alphabet | 100 | If Merchant Aggregator = Y, M |
| 10 | If Merchant / Payment Aggregator = Yes; Merchant / Payment Aggregator ID | Alphanumeric (Special characters allowed) | 14 | If Merchant Aggregator = Y, M |
| 11 | If Merchant / Payment Aggregator = Yes; Contact number | Numeric | 10 | If Merchant Aggregator = Y, M |
| 12 | If Merchant / Payment Aggregator = Yes; Email ID | Alphanumeric | 100 | If Merchant Aggregator = Y, M |

### On-boarded / Acquired merchant location details
| Field No. | Field | Validation | Length | Mandatory (M) / Optional (O) |
| --- | --- | --- | --- | --- |
| 13 | Address 1 | Alphanumeric with special characters and spaces | 100 | M |
| 14 | Address 2 | Alphanumeric with special characters and spaces | 100 | O |
| 17 | State# | As per code (https://censusindia.gov.in/2011census/ List of villages and towns.aspx) | 2 | M |
| 18 | District# | As per code (https://censusindia.gov.in/2011census/ List of villages and towns.aspx) | 3 | M |
| 19 | Sub-district# | As per code (https://censusindia.gov.in/2011census/ List of villages and towns.aspx) | 5 | M |
| 20 | Revenue centre# | As per code (consistent with CISBI) | 6 | M |
| 21 | Population of revenue center# | Number - To be populated by NPCI | 10 | M |
| 22 | Population group (metro, urban, semi-urban, rural) $ | Alphabet - To be populated by NPCI | 1 | M |
| 23 | Tier (I-VI) $ | Number - To be populated by NPCI | 1 | M |
| 24 | MIC | Alphanumeric - To be populated by Acquiring Bank | 20 | M |
'''
pages[16]='''NOTE:
(i) In case there are multiple layers of Merchants / Payment Aggregators involved, the details of only the first Merchant / Payment Aggregator on-boarded by the bank / non-bank PSO are to be reported.
(ii) #: Information for fields 17 to 21 must be taken from the latest available data of census of India.
(iii) $: Fields 22 and 23 will be derived fields based on field no. 21 (i.e. Population of revenue center).

### File 2: Payment touch point details: Payment acceptance infrastructure deployed by the merchant acquired / on-boarded by Acquiring Bank
| Field No. | Field | Validation | Length | Mandatory (M) / Optional (O) |
| --- | --- | --- | --- | --- |
| 1 | Type (UPI QR code, Sound Box) (Table A) | Number | 2 | M |
| 2 | Terminal sub-type (Table A) | Number | 2 | M |
| 3 | Merchant ID | Alphanumeric | 14 | M |
| 4 | Merchant name | Alphanumeric | 100 | M |
| 5 | Terminal ID | Alphanumeric | 9 | M |
| 6 | Other reference code (if any) | Alphanumeric | 20 | O |
| 7 | Status (Operational / Inactive / Closed) | Operational-O Inactive-I Closed-C | 1 | M |
| 8 | Date of commencement of operation | Date | DDMMYYYY | M |
| 9 | Date of closure (if discontinued) | Date | DDMMYYYY | O |
| 10 | Verified/Updated on date (Date of update of information / Date of validation of information by bank / non-bank PSO) | Date | DDMMYYYY | O |
| 11 | Opened under scheme (if any) (In case the payment touch point was deployed under any special scheme, name of the scheme to be mentioned) | Alphanumeric | 100 | O |

### Terminal (touch point) location details
| Field No. | Field | Validation | Length | Mandatory (M) / Optional (O) |
| --- | --- | --- | --- | --- |
| 12 | Address 1 | Alphanumeric with special characters and spaces | 100 | M |
| 13 | Address 2 | Alphanumeric with special characters and | 100 | O |
'''
pages[17]='''### Terminal (touch point) location details (continued)
Field 13 validation continued from previous page: spaces.

| Field No. | Field | Validation | Length | Mandatory (M) / Optional (O) |
| --- | --- | --- | --- | --- |
| 14 | Post office name | Alphabets (consistent with CISBI) | 50 | O |
| 15 | PIN code | Number | 6 | M |
| 16 | State# | As per code (https://censusindia.gov.in/2011census/ List of villages and towns.aspx) | 2 | M |
| 17 | District# | As per code (https://censusindia.gov.in/2011census/ List of villages and towns.aspx) | 3 | M |
| 18 | Sub-district# | As per code (https://censusindia.gov.in/2011census/ List of villages and towns.aspx) | 5 | M |
| 19 | Revenue centre# | As per code (consistent with CISBI) | 6 | M |
| 20 | Population of revenue center# | Number - To be populated by NPCI | 10 | M |
| 21 | Population group (metro, urban, semi-urban, rural) $ | Alphabet - To be populated by NPCI | 1 | M |
| 22 | Tier (I-VI) $ | Number - To be populated by NPCI | 1 | M |
| 23 | Latitude (up to 6 decimal place) | Number - (XX.XXXXXX) | 9 | M |
| 24 | Longitude (up to 6 decimal place) | Number - (XX.XXXXXX) | 9 | M |
| 25 | Operation | Insert-I Update-U | 1 | M |

NOTE:
(i) #: Information for fields 16 to 20 must be taken from the latest available data of census of India.
(ii) $: Fields 21 and 22 will be derived fields based on field no. 20 (i.e. Population of revenue center).
(iii) Inactive terminal is a terminal not in use for 90 days.
(iv) For latitude / longitude, the accurate coordinates are required, as far as possible. In case of remote locations where connectivity is an issue, the closest possible co-ordinates may be reported. The reported co-ordinates should not be beyond 1km of the actual terminal under any circumstances.
(v) Acquiring banks are required to report details of the following terminals deployed by them.

### Table A
| No. | Name | Code |
| --- | --- | --- |
| 1 | UPI QR | 22 |
| 2 | Soundbox | 23 |
'''
pages[18]='''Acquiring banks must ensure that any terminals deployed by sub-merchants shall also be reported under the respective.

### Component B: Transaction growth
| Particulars | Previous quarter | Claim quarter |
| --- | --- | --- |
| Eligible Transaction volume | | |
| Incremental Eligible Transaction volume | - | |
| Quarter-on-quarter growth (%) | - | |
| Applicable incentive rate, as per Scheme | - | |
| Incentive amount claimed under Component B (₹) | - | |

### Component C: Incremental growth
| Particulars | Previous quarter | Claim quarter |
| --- | --- | --- |
| Eligible Transaction value in Targeted Geographies (₹) | | |
| Incremental Eligible Transaction value (₹) | - | |
| Applicable incentive rate, as per Scheme | - | |
| Incentive amount claimed under Component C (₹) | - | |

### iii. Total incentive claimed
| Component | Amount claimed (₹) |
| --- | --- |
| A New merchant onboarding | |
| B Transaction growth | |
| C Incremental growth | |
| Total incentive amount claimed | |
'''
pages[20]='''## Annexure IV: Illustrative Examples
### Example 1: New Merchant Onboarding (Component A)
- An Acquiring Bank onboards 1,000 new small merchants in Tier-4 towns during Q1.
- Each merchant completes 25+ Eligible Transactions in 2 of 3 months with minimum ₹5,000 monthly value.
- The Acquiring Bank deploys 1,000 Physical QRs and 200 Soundboxes.
Incentive = (1,000 × ₹300) + (200 × ₹750) = ₹3,00,000 + ₹1,50,000 = ₹4,50,000.

### Example 2: Transaction Growth (Component B)
- An Acquiring Bank maintains 5% QoQ growth for eligible small merchants. Aggregate transaction value of eligible transactions (≤ ₹2,000) in the quarter is ₹50 crore.
- Base incentive = 0.03% × ₹50,00,00,000 = ₹1,50,000.
If 40% of this value is from Targeted Geographies, additional 50% incentive applies to that portion:
- Additional = 50% × 0.03% × ₹20,00,00,000 = ₹30,000.
- Total Component B incentive = ₹1,50,000 + ₹30,000 = ₹1,80,000.

### Example 3: Incremental Growth (Component C)
- An Acquiring Bank in Targeted Geographies records incremental eligible transaction value of ₹10 crore over the previous quarter
- Component C incentive = 0.20% × ₹10,00,00,000 = ₹2,00,000.
- This is over and above the Component B incentive earned on the same transactions
'''
pages[21]='''## Annexure V: Timeline and Milestones
| Activity | Timeline |
| --- | --- |
| Fund Contribution Collection | Quarterly, within 15 days of quarter end |
| Claim Submission by Acquiring Bank | Within 30 days of quarter end |
| Extended Period for Claim Submission by Acquiring Bank | A one-time extended submission window of an additional 30 days may be permitted |
| Incentive Settlement by NPCI | Within 30 days of claim validation |

## Annexure VI: Fraud & Risk Control Framework
| Risk | Control |
| --- | --- |
| Duplicate merchant claims | Unique merchant identifier + deduplication |
| Duplicate device claims | Device serial/QR ID validation |
| Artificial sub-₹2,000 splitting | Pattern analytics and threshold monitoring |
| Circular transactions | Velocity/counterparty analysis |
| Inactive deployments | Activity/retention test |
| Merchant migration | Historical merchant-level reconciliation |
| False geography | Geo-validation |
| Over-claim | Automated calculation + participant certification |

## Annexure VII: Grievance & Dispute Resolution
| Level | Forum | Indicative TAT |
| --- | --- | --- |
| Level 1 | Scheme Operations – UPI Product Team | 30 working days from the date the compliant was referred to NPCI |
| Level 2 | MD&CEO or Executive Director of NPCI | 30 working days from the date the compliant was referred to Level 2 |

In case the dispute remains unresolved, the participant shall have the right to approach appropriate authorities under applicable law.
'''
pages[22]='''## Annexure VIII: RACI
| Activity | NPCI | Acquirer | Steering Committee |
| --- | --- | --- | --- |
| Scheme administration | A/R | C | C |
| Claim generation | C | R | I |
| Validation | A/R | A/R | C |
| Settlement | A/R | C | I |
| Fund monitoring | A/R | C | A |
| Policy changes | R | C | A/R |

A = Accountable; R = Responsible; C = Consulted; I = Informed
'''
# Reflow prose without merging headings, list items or Markdown table rows.
text='\n\n'.join(f'<!-- Page {n} -->\n\n{pages[n].strip()}' for n in range(1,23))+'\n'
(root/'reviewed.md').write_text(text,encoding='utf8')
sha=lambda b:hashlib.sha256(b).hexdigest()
(root/'review-record.json').write_text(json.dumps(dict(review='AI visual comparison against all 22 rendered PDF pages; independent review pending',
 original_pdf_sha256='90f9f9e63526692fa299931ba8bce6269678bea7e122fb3d89c72644d718ef3c',
 reviewed_markdown_sha256=sha(text.encode()),
 pages=[dict(page=n,raw_ocr_sha256=sha(raw[n-1]['text'].encode()),reviewed_text_sha256=sha(pages[n].strip().encode())) for n in range(1,23)],
 source_discrepancies_preserved=['Section 11(b) says monthly contributions; Annexure V says quarterly.','Section 11(e) says settlement within 30 days of claim submission; Annexure V says claim validation.','File 1 numbering jumps from 14 to 17 as printed.'],
 omitted='Repeating logos, decorative slogans and running page numbers; physical PDF page markers retained.'),ensure_ascii=False,indent=2),encoding='utf8')
