# What changed in the UPI Lite limits addendum compared with the baseline? Include source-backed conditions and dates, and identify unresolved

Status: Draft | Version: 2

Location: active

Local reviewer attribution is not authentication. Imported snapshots do not certify current applicability.

## Question

What changed in the UPI Lite limits addendum compared with the baseline? Include source-backed conditions and dates, and identify unresolved points.

## Documented findings

The 2025 addendum \(Circular 169A\) increases the per\-transaction limit from ₹500 to ₹1,000 and raises the total account limit from ₹2,000 to ₹5,000, whereas the 2023 baseline \(Circular 169\) had set the per\-transaction limit at ₹500 with a total limit of ₹2,000. [S5, S2]

## Supplied operating context (not independently verified)

Not supplied; institution-specific impact is not established.

## Analyst-proposed actions (not source requirements)

Pending analyst assessment.

## Questions for review

Check applicability, completeness and required internal evidence.

## Review history

[
  {
    "id": 1,
    "item_id": "34f5fa7bc756481ea0b74e9d707d9d59",
    "version": 1,
    "at": "2026-11-01T13:34:55.532084+00:00",
    "action": "created",
    "reviewer": "",
    "note": ""
  },
  {
    "id": 2,
    "item_id": "34f5fa7bc756481ea0b74e9d707d9d59",
    "version": 1,
    "at": "2026-11-01T13:34:55.568304+00:00",
    "action": "generation_started",
    "reviewer": "",
    "note": ""
  },
  {
    "id": 3,
    "item_id": "34f5fa7bc756481ea0b74e9d707d9d59",
    "version": 2,
    "at": "2026-11-01T13:35:15.235901+00:00",
    "action": "generated",
    "reviewer": "",
    "note": ""
  }
]

## Snapshot

{
  "corpus": "d205ac78542f0e94d70f2beb68cd48b0ba242d1ef0024492c23bd32f67f889c8",
  "sources": {
    "2023-UPI-169": "43e3891dc593a4b990b97becff930fc412bceef6be7332e3faf694fc0fc17c04",
    "2025-OC-169A": "9cff6449b86b0900a97a9ad031dac782fb4365ced7772b3604465d77e01c36d6"
  },
  "models": {
    "generation_model": "qwen3.5:9b",
    "embedding_model": "qwen3-embedding:0.6b",
    "context_length": 16384,
    "max_output_tokens": 3072
  },
  "installed_models": {
    "status": "available",
    "digests": {
      "qwen3.5:9b": "6488c96fa5faab64bb65cbd30d4289e20e6130ef535a93ef9a49f42eda893ea7",
      "qwen3-embedding:0.6b": "ac6da0dfba84a81fdbfbaf330198c33cd77c4cdfc53e8bc50eb581914a15621d"
    }
  },
  "graph": "6f31ab81eccd69f0568728cb0c4ae7da244295851e7f72e52c69cd073c9d2c45"
}

## Sources

### S1 — Addendum to Enhancement in UPI LITE Limits, page 1

https://www.npci.org.in/uploads/UPI_OC_No_169_A_FY_202425_Addendum_to_Enhancement_in_UPI_LITE_Limits_270c24bcbc.pdf

NPCI/UPI/OC No. 169 A/2024-25 — 27th February 2025 To, All UPI Members Dear Sir/Madam, **Subject: Addendum to Enhancement in UPI LITE Limits** With reference to the NPCI/UPI/OC No. 138/2021-22, dated 16th March 2022 and NPCI/UPI/OC No. 169/2023-24, dated 31st August 2023, UPI LITE was introduced and transaction limit was increased from ₹200 from ₹500 respectively. > Transcription note: the source itself uses “from ₹200 from ₹500”; that wording is retained.

### S2 — Enhancement in UPI LITE transaction limit to ₹500, page 1

https://www.npci.org.in/uploads/UPI_OC_169_Enhancement_in_UPI_LITE_transaction_limit_to_Rs_500_0188d612d9.pdf

NPCI/UPI/OC No. 169/2023-24 31st August 2023 To All Member-Unified Payments Interface (UPI) Dear Madam/Sir, **Subject: Enhancement in UPI LITE transaction limit to ₹500** UPI LITE has been designed to play a vital role in reducing infrastructure load on the Core Banking System of the banks. This feature has been making the small value transactions faster and highly reliable for transaction value below ₹200. As per the latest circular issued by RBI on 24th August, 2023 vide Circular No: RBI/2023-24/57 CO.DPSS.POLC.No.S526/02-14-003/2023-24 with subject ‘Enhancing transaction limits for Small Value Digital Payments in Offline Mode’, the upper limit of an offline payment transaction is now increased from ₹200 to ₹500. In view of the above, the per transaction value limit for UPI LITE (Purpose code 44 - Online and 45 - Offline) has now been enhanced to ₹500. The details are as below: | UPI LITE Limit | Previous Limit | New Limit | |---|---|---| | Per Transaction | ₹200 | ₹500 | | Max balance in UPI lite account | ₹2000 | ₹2000 (No change) | The existing UPI pricing shall be applicable for transaction amount ₹201-₹500 for both P2P and P2M transactions. With reference to the above, Member Banks (Payee PSP), Third Party App providers (TPAPs), Merchants and other payment providers are requested to take note of the above enhancement

### S3 — Addendum to Enhancement in UPI LITE Limits, page 2

https://www.npci.org.in/uploads/UPI_OC_No_169_A_FY_202425_Addendum_to_Enhancement_in_UPI_LITE_Limits_270c24bcbc.pdf

Annexure A 4. NPClI circular, ‘Introduction of “On-Device wallet” — UPI LITE for Small Value Transactions’ vide No. NPCI/UPI/OC No. 138/2021-22, dated 16" March 2022

### S4 — Enhancement in UPI LITE transaction limit to ₹500, page 1

https://www.npci.org.in/uploads/UPI_OC_169_Enhancement_in_UPI_LITE_transaction_limit_to_Rs_500_0188d612d9.pdf

₹201-₹500 for both P2P and P2M transactions. With reference to the above, Member Banks (Payee PSP), Third Party App providers (TPAPs), Merchants and other payment providers are requested to take note of the above enhancement and undertake requisite changes on the App & application systems. Members are requested to make the necessary changes with immediate effect. Yours sincerely, SD/- Kunal Kalawatia Chief of Products

### S5 — Addendum to Enhancement in UPI LITE Limits, page 1

https://www.npci.org.in/uploads/UPI_OC_No_169_A_FY_202425_Addendum_to_Enhancement_in_UPI_LITE_Limits_270c24bcbc.pdf

1. As per the latest notification issued by RBI on 4th December 2024 vide circular no. RBI/2021-22/146 CO.DPSS.POLC.No.S1264/02-14-003/2021-2022 with subject ‘Framework for Facilitating Small Value Digital Payments in Offline Mode’, for UPI LITE, the enhanced limits shall be ₹1,000 per transaction with ₹5,000 being the total limit. Replenishment of used limit shall be allowed only in online mode with AFA. Customer will further have the option to set Auto Top-up for limit replenishment as per NPCI circular, ‘Introduction of Auto Top-up on UPI LITE’, vide No. NPCI/UPI/OC No. 205/2024-25, dated 27th August 2024. The details of the LITE limits are as below: | Description | UPI LITE — Existing | UPI LITE — New | UPI LITE X (Offline) — No Change | |---|---|---|---| | Per Transaction Limit | ₹500 | ₹1000 | ₹500 | | Total Limit at any point in time | ₹2000 | ₹5000 | ₹2000 | The new limits shall apply to and govern all existing NPCI circulars pertaining to UPI LITE limit (Annexure A). All the members are required to make the necessary changes pertaining to limit increase immediately.

### S6 — Addendum to Enhancement in UPI LITE Limits, page 2

https://www.npci.org.in/uploads/UPI_OC_No_169_A_FY_202425_Addendum_to_Enhancement_in_UPI_LITE_Limits_270c24bcbc.pdf

2. NPCI circular, ‘Enhancement in UPI LITE transaction limit to %500’ vide No. NPCI/UPI/OC No.169/2023-24, dated 31* August 2023

### S7 — Addendum to Enhancement in UPI LITE Limits, page 1

https://www.npci.org.in/uploads/UPI_OC_No_169_A_FY_202425_Addendum_to_Enhancement_in_UPI_LITE_Limits_270c24bcbc.pdf

2. Issuer banks live on UPI LITE shall identify all the UPI LITE accounts that have had zero transactions in the past six months. Any balances in these dormant LITE accounts shall be refunded to the source bank account. Issuer banks shall implement the changes by 30th June 2025. Yours sincerely, SD/- Kunal Kalawatia Chief of Product

### S8 — Addendum to Enhancement in UPI LITE Limits, page 2

https://www.npci.org.in/uploads/UPI_OC_No_169_A_FY_202425_Addendum_to_Enhancement_in_UPI_LITE_Limits_270c24bcbc.pdf

3. NPC circular, ‘Customer awareness and engagement for UPI LITE Enablement and Top-up’ vide No. NPCI/UPI/OC No.179/2023-24, dated 02"* November 2023

### S9 — Addendum to Enhancement in UPI LITE Limits, page 2

https://www.npci.org.in/uploads/UPI_OC_No_169_A_FY_202425_Addendum_to_Enhancement_in_UPI_LITE_Limits_270c24bcbc.pdf

4. NPCI circular, ‘introduction of UP! TAP & PAY mode of Payments’ vide No. NPCI/UPI/OC No.186/2023-24, dated 19"" December 2023

### S10 — Addendum to Enhancement in UPI LITE Limits, page 2

https://www.npci.org.in/uploads/UPI_OC_No_169_A_FY_202425_Addendum_to_Enhancement_in_UPI_LITE_Limits_270c24bcbc.pdf

5. NPCI circular, ‘Introduction of Auto Top-up on UPI LITE’ vide No. NPCI/UPI/OC No.205/2024-25, dated 27" August 2024

## Automated review limitations

{
  "coverage": {
    "status": "issues_flagged",
    "findings": [
      {
        "kind": "possible_conflict",
        "reason": "The answer states the baseline total limit was ₹2,000 (citing S2), but S2.1 explicitly shows a table where the 'Max balance in UPI lite account' remained at ₹2,000 with '(No change)'. The answer correctly identifies the new limits from S5 but fails to note that S2 already established the ₹2,000 total limit as unchanged from its previous ₹2,000 state, creating a potential misinterpretation of what 'changed' versus what was 'retained' in the baseline description.",
        "evidence_ids": [
          "S1.1",
          "S2.1",
          "S5.1"
        ],
        "quotes": [
          {
            "citation": "S1",
            "quote": "NPCI/UPI/OC No. 169 A/2024-25 — 27th February 2025 To, All UPI Members Dear Sir/Madam, **Subject: Addendum to Enhancement in UPI LITE Limits** With reference to the NPCI/UPI/OC No. 138/2021-22, dated 16th March 2022 and NPCI/UPI/OC No. 169/2023-24, dated 31st August 2023, UPI LITE was introduced and transaction limit was increased from ₹200 from ₹500 respectively. > Transcription note: the source itself uses “from ₹200 from ₹500”; that wording is retained."
          },
          {
            "citation": "S2",
            "quote": "NPCI/UPI/OC No. 169/2023-24 31st August 2023 To All Member-Unified Payments Interface (UPI) Dear Madam/Sir, **Subject: Enhancement in UPI LITE transaction limit to ₹500** UPI LITE has been designed to play a vital role in reducing infrastructure load on the Core Banking System of the banks. This feature has been making the small value transactions faster and highly reliable for transaction value below ₹200. As per the latest circular issued by RBI on 24th August, 2023 vide Circular No: RBI/2023-24/57 CO.DPSS.POLC.No.S526/02-14-003/2023-24 with subject ‘Enhancing transaction limits for Small Value Digital Payments in Offline Mode’, the upper limit of an offline payment transaction is now increased from ₹200 to ₹500. In view of the above, the per transaction value limit for UPI LITE (Purpose code 44 - Online and 45 - Offline) has now been enhanced to ₹500. The details are as below: | UPI LITE Limit | Previous Limit | New Limit | |---|---|---| | Per Transaction | ₹200 | ₹500 | | Max balance in UPI lite account | ₹2000 | ₹2000 (No change) | The existing UPI pricing shall be applicable for transaction amount ₹201-₹500 for both P2P and P2M transactions. With reference to the above, Member Banks (Payee PSP), Third Party App providers (TPAPs), Merchants and other payment providers are requested to take note of the above enhancement"
          },
          {
            "citation": "S5",
            "quote": "1. As per the latest notification issued by RBI on 4th December 2024 vide circular no. RBI/2021-22/146 CO.DPSS.POLC.No.S1264/02-14-003/2021-2022 with subject ‘Framework for Facilitating Small Value Digital Payments in Offline Mode’, for UPI LITE, the enhanced limits shall be ₹1,000 per transaction with ₹5,000 being the total limit. Replenishment of used limit shall be allowed only in online mode with AFA. Customer will further have the option to set Auto Top-up for limit replenishment as per NPCI circular, ‘Introduction of Auto Top-up on UPI LITE’, vide No. NPCI/UPI/OC No. 205/2024-25, dated 27th August 2024. The details of the LITE limits are as below: | Description | UPI LITE — Existing | UPI LITE — New | UPI LITE X (Offline) — No Change | |---|---|---|---| | Per Transaction Limit | ₹500 | ₹1000 | ₹500 | | Total Limit at any point in time | ₹2000 | ₹5000 | ₹2000 | The new limits shall apply to and govern all existing NPCI circulars pertaining to UPI LITE limit (Annexure A). All the members are required to make the necessary changes pertaining to limit increase immediately."
          }
        ]
      },
      {
        "kind": "scope_unclear",
        "reason": "The answer contrasts the 2023 baseline (Circular 169) with the 2025 addendum (Circular 169A) regarding limit increases. However, S1.1 contains a transcription note stating the source itself uses the phrase 'from ₹200 from ₹500', which is grammatically nonsensical and contradicts the clear table in S2.1 showing an increase from ₹200 to ₹500. The answer does not address this textual inconsistency in the baseline document's opening text versus its data table, leaving the exact wording of the baseline change ambiguous.",
        "evidence_ids": [
          "S1.1",
          "S2.1"
        ],
        "quotes": [
          {
            "citation": "S1",
            "quote": "NPCI/UPI/OC No. 169 A/2024-25 — 27th February 2025 To, All UPI Members Dear Sir/Madam, **Subject: Addendum to Enhancement in UPI LITE Limits** With reference to the NPCI/UPI/OC No. 138/2021-22, dated 16th March 2022 and NPCI/UPI/OC No. 169/2023-24, dated 31st August 2023, UPI LITE was introduced and transaction limit was increased from ₹200 from ₹500 respectively. > Transcription note: the source itself uses “from ₹200 from ₹500”; that wording is retained."
          },
          {
            "citation": "S2",
            "quote": "NPCI/UPI/OC No. 169/2023-24 31st August 2023 To All Member-Unified Payments Interface (UPI) Dear Madam/Sir, **Subject: Enhancement in UPI LITE transaction limit to ₹500** UPI LITE has been designed to play a vital role in reducing infrastructure load on the Core Banking System of the banks. This feature has been making the small value transactions faster and highly reliable for transaction value below ₹200. As per the latest circular issued by RBI on 24th August, 2023 vide Circular No: RBI/2023-24/57 CO.DPSS.POLC.No.S526/02-14-003/2023-24 with subject ‘Enhancing transaction limits for Small Value Digital Payments in Offline Mode’, the upper limit of an offline payment transaction is now increased from ₹200 to ₹500. In view of the above, the per transaction value limit for UPI LITE (Purpose code 44 - Online and 45 - Offline) has now been enhanced to ₹500. The details are as below: | UPI LITE Limit | Previous Limit | New Limit | |---|---|---| | Per Transaction | ₹200 | ₹500 | | Max balance in UPI lite account | ₹2000 | ₹2000 (No change) | The existing UPI pricing shall be applicable for transaction amount ₹201-₹500 for both P2P and P2M transactions. With reference to the above, Member Banks (Payee PSP), Third Party App providers (TPAPs), Merchants and other payment providers are requested to take note of the above enhancement"
          }
        ]
      },
      {
        "kind": "possible_conflict",
        "reason": "The answer claims the addendum raises the total account limit from ₹2,000 to ₹5,000. While S5.1 supports the new ₹5,000 limit, it also references NPCI circular No. 138/2021-22 (dated March 2022) in Annexure A (S3.1). The answer does not clarify if Circular 169A supersedes Circular 138 entirely or only modifies specific limits, leaving the applicability of older circulars like 138 alongside the new 169A unresolved.",
        "evidence_ids": [
          "S3.1",
          "S5.1"
        ],
        "quotes": [
          {
            "citation": "S3",
            "quote": "Annexure A 4. NPClI circular, ‘Introduction of “On-Device wallet” — UPI LITE for Small Value Transactions’ vide No. NPCI/UPI/OC No. 138/2021-22, dated 16\" March 2022"
          },
          {
            "citation": "S5",
            "quote": "1. As per the latest notification issued by RBI on 4th December 2024 vide circular no. RBI/2021-22/146 CO.DPSS.POLC.No.S1264/02-14-003/2021-2022 with subject ‘Framework for Facilitating Small Value Digital Payments in Offline Mode’, for UPI LITE, the enhanced limits shall be ₹1,000 per transaction with ₹5,000 being the total limit. Replenishment of used limit shall be allowed only in online mode with AFA. Customer will further have the option to set Auto Top-up for limit replenishment as per NPCI circular, ‘Introduction of Auto Top-up on UPI LITE’, vide No. NPCI/UPI/OC No. 205/2024-25, dated 27th August 2024. The details of the LITE limits are as below: | Description | UPI LITE — Existing | UPI LITE — New | UPI LITE X (Offline) — No Change | |---|---|---|---| | Per Transaction Limit | ₹500 | ₹1000 | ₹500 | | Total Limit at any point in time | ₹2000 | ₹5000 | ₹2000 | The new limits shall apply to and govern all existing NPCI circulars pertaining to UPI LITE limit (Annexure A). All the members are required to make the necessary changes pertaining to limit increase immediately."
          }
        ]
      },
      {
        "kind": "possible_conflict",
        "reason": "The answer mentions the addendum allows replenishment only in online mode with AFA (S5.1). However, S7.1 introduces a new requirement for issuer banks to identify dormant accounts and refund balances by June 30, 2025. The answer does not distinguish whether this dormancy/refund rule applies to the new ₹5,000 limit regime or is a separate operational instruction, blurring the scope of what 'changed' versus what is a parallel administrative duty.",
        "evidence_ids": [
          "S5.1",
          "S7.1"
        ],
        "quotes": [
          {
            "citation": "S5",
            "quote": "1. As per the latest notification issued by RBI on 4th December 2024 vide circular no. RBI/2021-22/146 CO.DPSS.POLC.No.S1264/02-14-003/2021-2022 with subject ‘Framework for Facilitating Small Value Digital Payments in Offline Mode’, for UPI LITE, the enhanced limits shall be ₹1,000 per transaction with ₹5,000 being the total limit. Replenishment of used limit shall be allowed only in online mode with AFA. Customer will further have the option to set Auto Top-up for limit replenishment as per NPCI circular, ‘Introduction of Auto Top-up on UPI LITE’, vide No. NPCI/UPI/OC No. 205/2024-25, dated 27th August 2024. The details of the LITE limits are as below: | Description | UPI LITE — Existing | UPI LITE — New | UPI LITE X (Offline) — No Change | |---|---|---|---| | Per Transaction Limit | ₹500 | ₹1000 | ₹500 | | Total Limit at any point in time | ₹2000 | ₹5000 | ₹2000 | The new limits shall apply to and govern all existing NPCI circulars pertaining to UPI LITE limit (Annexure A). All the members are required to make the necessary changes pertaining to limit increase immediately."
          },
          {
            "citation": "S7",
            "quote": "2. Issuer banks live on UPI LITE shall identify all the UPI LITE accounts that have had zero transactions in the past six months. Any balances in these dormant LITE accounts shall be refunded to the source bank account. Issuer banks shall implement the changes by 30th June 2025. Yours sincerely, SD/- Kunal Kalawatia Chief of Product"
          }
        ]
      }
    ],
    "basis": "Automated same-model review of supplied evidence only; not exhaustive or independent verification."
  },
  "withheld": [
    {
      "text": "The 2025 addendum introduces a new replenishment rule allowing used limits to be replenished only in online mode with AFA and offering an Auto Top-up option, which were not present in the 2023 baseline (S2).",
      "sources": [
        "S1"
      ],
      "draft_index": 2,
      "original_text": "The 2025 addendum (S1) introduces a new replenishment rule allowing used limits to be replenished only in online mode with AFA and offering an Auto Top-up option, which were not present in the 2023 baseline (S2).",
      "support_status": "unsupported",
      "review_reasons": [
        "Claim contains a number absent from cited text."
      ]
    },
    {
      "text": "The 2025 addendum (S7) adds a requirement for issuer banks to identify dormant UPI LITE accounts with zero transactions in six months and refund balances, with implementation by 30th June 2025; this requirement is absent from the 2023 baseline (S2).",
      "sources": [
        "S1"
      ],
      "draft_index": 3,
      "support_status": "unsupported",
      "review_reasons": [
        "Claim contains a number absent from cited text."
      ]
    },
    {
      "text": "The 2025 addendum references an RBI notification dated 4th December 2024 as the basis for the new limits, while the 2023 baseline referenced an RBI circular dated 24th August 2023.",
      "sources": [
        "S1",
        "S2"
      ],
      "draft_index": 4,
      "original_text": "The 2025 addendum (S1) references an RBI notification dated 4th December 2024 as the basis for the new limits, while the 2023 baseline (S2) referenced an RBI circular dated 24th August 2023.",
      "support_status": "unsupported",
      "review_reasons": [
        "Claim contains a number absent from cited text."
      ]
    },
    {
      "text": "The 2025 addendum states that the new limits shall apply to and govern all existing NPCI circulars pertaining to UPI LITE limit, effectively superseding earlier provisions in Annexure A.",
      "sources": [
        "S1"
      ],
      "draft_index": 5,
      "original_text": "The 2025 addendum (S1) states that the new limits shall apply to and govern all existing NPCI circulars pertaining to UPI LITE limit, effectively superseding earlier provisions in Annexure A.",
      "support_status": "unsupported",
      "review_reasons": [
        "The local model found that the cited evidence does not fully support the claim."
      ]
    }
  ],
  "warnings": [
    "Coverage is limited to the imported snapshot. Issue dates are not effective dates. OCR text may contain errors; verify figures and tables against the original.",
    "Requested aspects not located by passage heuristics: Dates and timelines. The answer may be partial.",
    "Research entity was not specified. Source-specific applicability must remain explicit in the answer.",
    "Claims are automatically checked against cited excerpts. This is not independent expert verification. Uncertain or unsupported claims are withheld for review.",
    "4 of 5 draft claims were withheld. The remaining statements may not fully answer your question; inspect the sources and review details.",
    "Citation IDs are validated. Whether each citation supports its claim still requires review.",
    "The answer may omit a material qualification or contain an unresolved difference in scope. Inspect the evidence review below."
  ]
}