# What limit did UPI OC169 introduce?

Status: Draft | Version: 1

Location: active

Local reviewer attribution is not authentication. Imported snapshots do not certify current applicability.

## Question

What limit did UPI OC169 introduce?

## Documented findings

UPI OC169 introduced a per transaction value limit of ₹500 for UPI LITE \(Purpose codes 44 and 45\), replacing the previous limit of ₹200. [S1] The circular also maintained the maximum balance in a UPI LITE account at ₹2000 with no change from the prior limit. [S1] This enhancement applied to both Peer\-to\-Peer \(P2P\) and Peer\-to\-Merchant \(P2M\) transactions for amounts between ₹201 and ₹500. [S1, S10]

## Original research settings

{
  "query": "What limit did UPI OC169 introduce?",
  "entity": "",
  "answer_style": "auto",
  "fiscal_year": "",
  "document_ids": [],
  "method": "hybrid",
  "series": "",
  "cutoff": "",
  "mode": "generate",
  "scope": "related",
  "feature": "",
  "route": "auto",
  "rerank": true
}

## Review history

[
  {
    "id": 4,
    "item_id": "7fc3f974d09e4ff684097bf62bf8cda2",
    "version": 1,
    "at": "2026-11-01T14:00:36.449995+00:00",
    "action": "research_answer_saved",
    "reviewer": "",
    "note": "Question, retrieval settings, cited answer and source snapshot copied from completed local research job."
  }
]

## Snapshot

{
  "corpus": "d205ac78542f0e94d70f2beb68cd48b0ba242d1ef0024492c23bd32f67f889c8",
  "sources": {
    "2023-UPI-169": "43e3891dc593a4b990b97becff930fc412bceef6be7332e3faf694fc0fc17c04",
    "2023-UPI-179": "08a4b8549e708c1872026d8f5ecb304dd24d5861831945fd7bbdd97eb91cfb54",
    "2023-UPI-185": "badd6513dfccee57eb7de84b4141ecbc0458e6f454adf717a68182c717078c50",
    "2024-OC-185A": "d0d81eb10066693cdc5d20f32e5e248cd9ea501f2b524e30640d251dcdb18da9",
    "2024-OC-201": "e80b60c91876264359117bed733f88bd2120947b17af76138bca7079131d8bfd",
    "2025-OC-169A": "9cff6449b86b0900a97a9ad031dac782fb4365ced7772b3604465d77e01c36d6",
    "npci-source-4e6fac099b791778ded35153": "79a8f1e072c7346e093cd48807d2cc9c252dbb1972d212fc8733f5b108ddcbbb",
    "npci-source-706238cb055a6f8abc2e1540": "1d0ddaa4d803128bbd7f5386fc5d046eb771f43e9821c34683f09bea2c1819e3",
    "npci-source-e1de425638eb4be25371f707": "414b7e3299d7cbbbce0e480f484c143d925131d821e9ccc6afa5602df1724ad2"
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

### S1 — Enhancement in UPI LITE transaction limit to ₹500, page 1

https://www.npci.org.in/uploads/UPI_OC_169_Enhancement_in_UPI_LITE_transaction_limit_to_Rs_500_0188d612d9.pdf

NPCI/UPI/OC No. 169/2023-24 31st August 2023 To All Member-Unified Payments Interface (UPI) Dear Madam/Sir, **Subject: Enhancement in UPI LITE transaction limit to ₹500** UPI LITE has been designed to play a vital role in reducing infrastructure load on the Core Banking System of the banks. This feature has been making the small value transactions faster and highly reliable for transaction value below ₹200. As per the latest circular issued by RBI on 24th August, 2023 vide Circular No: RBI/2023-24/57 CO.DPSS.POLC.No.S526/02-14-003/2023-24 with subject ‘Enhancing transaction limits for Small Value Digital Payments in Offline Mode’, the upper limit of an offline payment transaction is now increased from ₹200 to ₹500. In view of the above, the per transaction value limit for UPI LITE (Purpose code 44 - Online and 45 - Offline) has now been enhanced to ₹500. The details are as below: | UPI LITE Limit | Previous Limit | New Limit | |---|---|---| | Per Transaction | ₹200 | ₹500 | | Max balance in UPI lite account | ₹2000 | ₹2000 (No change) | The existing UPI pricing shall be applicable for transaction amount ₹201-₹500 for both P2P and P2M transactions. With reference to the above, Member Banks (Payee PSP), Third Party App providers (TPAPs), Merchants and other payment providers are requested to take note of the above enhancement

### S2 — AePS Risk |004| FY 21 22 | AePS Fraud Liability Shift Guidelines, page 8

https://www.npci.org.in/uploads/RMD_004_Ae_PS_Fraud_Liability_Shift_Guidelines_836dda13b9.pdf

C. Did BC/BC agent/CSP collect any ID proof of the customer?

### S3 — Implementation of Rs 5 Lakh limit per transaction for specific categories in UPI, page 1

https://www.npci.org.in/uploads/UPI_OC_185_Implementation_of_Rs_5_Lakh_limit_per_transaction_for_specific_categories_in_UPI_65fd071f6c.pdf

HRT WERT Bras PRT NATIONAL PAYMENTS CORPORATION OF INDIA NPCI/UPI/OC-185/2023-24 19" December 2023 To, All Members of UPI Dear MadanVSir, Implementation of Rs 5 Lakh limit per transaction for specific categories in UPI With UPI emerging as a preferred payment method, there is a need to enhance the per transaction limit in UPI for specific categories, as per the RBI Statement on Developmental and Regulatory Policies, dated 8'" December 2023. In view of the above, the per transaction value limit in UP] has now been enhanced to = 5 lakhs for merchants under categories aligned to hospitals and educational services. This enhanced limit shall only be applicable to ‘Verified Merchants’. To enable this enhancement:

### S4 — Addendum to OC 185 - Implementation of Rs 5 Lakh limit per transaction for specific categories in UPI, page 1

https://www.npci.org.in/uploads/UPI_OC_No_185_A_FY_24_25_Implementation_of_Rs_5_Lakh_limit_per_transaction_for_specific_categories_in_UPI_054c82bc8b.pdf

sae ersshr aprary Pere NATIONAL PAYMENTS CORPORATION OF INDIA NPCI/UPI/2024-25/0C/185A 24" August 2024 To All Members of UPI, Dear Madan/Sir, Subject: Addendum to OC 185 - Implementation of Rs 5 Lakh limit per transaction for specific categories in UPI With UPI emerging as a preferred payment method, there is a need to enhance the per transaction limit in UPI for specific categories. This proposed enhancement aligns with previous limit enhancements implemented through circulars such as NPCI/UPI/OC-127/2021- 2022 dated 9'" December 2021 and NPCI/UPI/OC-185/2023-2024 dated 19" December 2023. In view of the above, the per transaction value limit in UPI has now been enhanced to = 5 lakhs for entities under categories aligned to tax payments. This enhanced limit shall only be applicable to ‘Verified Merchants’, in the applicable category. To enable this enhancement:

### S5 — Addendum to Enhancement in UPI LITE Limits, page 1

https://www.npci.org.in/uploads/UPI_OC_No_169_A_FY_202425_Addendum_to_Enhancement_in_UPI_LITE_Limits_270c24bcbc.pdf

NPCI/UPI/OC No. 169 A/2024-25 — 27th February 2025 To, All UPI Members Dear Sir/Madam, **Subject: Addendum to Enhancement in UPI LITE Limits** With reference to the NPCI/UPI/OC No. 138/2021-22, dated 16th March 2022 and NPCI/UPI/OC No. 169/2023-24, dated 31st August 2023, UPI LITE was introduced and transaction limit was increased from ₹200 from ₹500 respectively. > Transcription note: the source itself uses “from ₹200 from ₹500”; that wording is retained.

### S6 — UPI OC 127 - Implementation of Rs 5 Lakh limit per transaction for specific categories in UPI, page 1

https://www.npci.org.in/uploads/UPI_OC_127_Implementation_of_Rs_5_Lakh_limit_per_transaction_for_specific_categories_in_UPI_9c0353fa31.pdf

NPCI NATIONALPAYMENTSCORPORATIONOFINDIA NPCI/UPI/OCNo.127/2021-22 gthDecember,2021 ToAllMember-UnifiedPaymentsInterface(UPl) DearMadam/Sir, Subject:lImplementationof Rs5Lakh limitpertransactionforSpecificCategories inUPl With UPl emerging as a preferred payment method, there is need to extend the per transaction limit in UPl which ispresentlyuptoRs2Lakhpertransactionforspecificusecases. In view of the above,theper transactionvalue limit inUPl has been now enhanced to Rs 5 lakh for Retail Direct SchemeandUPIbasedASBAIPO.Thedetailsareasbelow Foruse-case qualifying underthefollowing business categories; Category Identifier Purpose Code01 InitiaiPublicOffering(IPO) MCC - 6211 GSec throughRBl Retail Direct PurposeCode25 Scheme(RDS)* MCC - 6211 *For RDS wehave introduced a new purpose as an identifier which is purpose code 25.Memberbank acting as an acquirer for RDS scheme shall send the transaction with the new purpose code All such transactions shall be considered under "Verified Merchant"and appropriate rules will be applicable. Merchants and other payment providers are requested to take note of the above enhancement and undertake requisite changeson the App&application systems.Members arerequestedtomake the necessary changes by 14th December, 2021. Yours sincerely, Praveena Rai ChiefOperatingOfficer 1001A,TheCapital,BWing,10thFlo0r, BandraKurlaComplex,Bandra(E),Mumbai4ooO51. T:+912240009100F:+912240009101 contact@npci.org.inwww.npci.org.in CIN:U74990MH2008NPL189067

### S7 — OC 151 - UPI AUTOPAY AFA limit enhancement and compliance, page 1

https://www.npci.org.in/uploads/OC_151_UPI_AUTOPAY_AFA_limit_enhancement_and_compliance_69994c07fd.pdf

4. A reference is invited to Circular RBl/2022-23/73CO.DPSS.POLC.No.S-518/02.14.003/2022- 23 issued by Reserve Bank of India, dated 16th June 2022 with the subject “Processing of e- mandates for recurring transactions". The said circular mentions the enhancement of the Additional Factor of Authentication (AFA) limit from 5,000/- to 15,000/- per transaction. In line with the aforementioned RBI circular, UPI AUTOPAY AFA (viz. UPI PIN) limit has been enhanced from 5,000/- to 15,000/- per transaction, with immediate effect.

### S8 — Introduction of “UPI Circle” – Delegated Payments for secondary users, page 2

https://www.npci.org.in/uploads/UPI_OC_No_201_FY_24_25_Introduction_of_UPI_Circle_Delegated_Payments_for_secondary_users_cf6799f126.pdf

7. For full delegation, Members shall ensure a maximum monthly limit of ₹15,000/- per delegation and maximum per transaction limit of ₹5000

### S9 — Addendum to OC 185 - Implementation of Rs 5 Lakh limit per transaction for specific categories in UPI, page 2

https://www.npci.org.in/uploads/UPI_OC_No_185_A_FY_24_25_Implementation_of_Rs_5_Lakh_limit_per_transaction_for_specific_categories_in_UPI_054c82bc8b.pdf

1. For RuPay Credit Card on UPI, transaction limits shall be followed as per NPCI/2023- 24/RuPay/022.

### S10 — Enhancement in UPI LITE transaction limit to ₹500, page 1

https://www.npci.org.in/uploads/UPI_OC_169_Enhancement_in_UPI_LITE_transaction_limit_to_Rs_500_0188d612d9.pdf

₹201-₹500 for both P2P and P2M transactions. With reference to the above, Member Banks (Payee PSP), Third Party App providers (TPAPs), Merchants and other payment providers are requested to take note of the above enhancement and undertake requisite changes on the App & application systems. Members are requested to make the necessary changes with immediate effect. Yours sincerely, SD/- Kunal Kalawatia Chief of Products

### S11 — AePS Risk |004| FY 21 22 | AePS Fraud Liability Shift Guidelines, page 8

https://www.npci.org.in/uploads/RMD_004_Ae_PS_Fraud_Liability_Shift_Guidelines_836dda13b9.pdf

D. What was the location of the BC/BC agent/CSP on the date of disputed transaction? Whether the BC/BC agent/CSP is working from a fixed location? If so, what is the

### S12 — AePS Risk |004| FY 21 22 | AePS Fraud Liability Shift Guidelines, page 8

https://www.npci.org.in/uploads/RMD_004_Ae_PS_Fraud_Liability_Shift_Guidelines_836dda13b9.pdf

B. RegistermaintainedbyBC/BC agent/CSP (YES/NO).IfYES,sharedetails

### S13 — Implementation of Rs 5 Lakh limit per transaction for specific categories in UPI, page 1

https://www.npci.org.in/uploads/UPI_OC_185_Implementation_of_Rs_5_Lakh_limit_per_transaction_for_specific_categories_in_UPI_65fd071f6c.pdf

1. Banks/PSPs/UPI] Apps shall ensure that per transaction limit has been enhanced for the above-mentioned categories of merchants.

### S14 — Addendum to OC 185 - Implementation of Rs 5 Lakh limit per transaction for specific categories in UPI, page 1

https://www.npci.org.in/uploads/UPI_OC_No_185_A_FY_24_25_Implementation_of_Rs_5_Lakh_limit_per_transaction_for_specific_categories_in_UPI_054c82bc8b.pdf

1. Banks/PSPs/UPI Apps shall ensure that per transaction limit has been enhanced for the categories of verified merchants. (Refer Annexure)

### S15 — Addendum to Enhancement in UPI LITE Limits, page 1

https://www.npci.org.in/uploads/UPI_OC_No_169_A_FY_202425_Addendum_to_Enhancement_in_UPI_LITE_Limits_270c24bcbc.pdf

1. As per the latest notification issued by RBI on 4th December 2024 vide circular no. RBI/2021-22/146 CO.DPSS.POLC.No.S1264/02-14-003/2021-2022 with subject ‘Framework for Facilitating Small Value Digital Payments in Offline Mode’, for UPI LITE, the enhanced limits shall be ₹1,000 per transaction with ₹5,000 being the total limit. Replenishment of used limit shall be allowed only in online mode with AFA. Customer will further have the option to set Auto Top-up for limit replenishment as per NPCI circular, ‘Introduction of Auto Top-up on UPI LITE’, vide No. NPCI/UPI/OC No. 205/2024-25, dated 27th August 2024. The details of the LITE limits are as below: | Description | UPI LITE — Existing | UPI LITE — New | UPI LITE X (Offline) — No Change | |---|---|---|---| | Per Transaction Limit | ₹500 | ₹1000 | ₹500 | | Total Limit at any point in time | ₹2000 | ₹5000 | ₹2000 | The new limits shall apply to and govern all existing NPCI circulars pertaining to UPI LITE limit (Annexure A). All the members are required to make the necessary changes pertaining to limit increase immediately.

### S16 — Customer awareness and engagement for UPI LITE Enablement and Top up, page 1

https://www.npci.org.in/uploads/UPI_OC_No_179_FY_23_24_Customer_awareness_and_engagement_for_UPI_LITE_Enablement_and_Top_up_ab742a2d5d.pdf

ardryr weer yrart Freep NATIONAL PAYMENTS CORPORATION OF INDIA NPCI/UPUOC No.179/2023-24 2"4 November 2023 To, All Members, Unified Paymenis Interface (UPI) Dear Madan/Sir, Subject: Customer awareness and engagement for UPI LITE Enablement and Top-up This is in reference to NPCI circular NPC] /UPI/OC No.138/2021-22, dated 16 March 2022 with subject ‘Introduction of “On-Device wallet’ — UPI LITE for Small Value Transactions’ and NPCI/UPI/OC No.169/2023-24, dated 31% August 2023 with subject ‘Enhancement in UPI LITE transaction limit to 500’, whereby guidelines to operationalize UP! LITE small value transactions have been introduced. The objective of introducing UPI LITE was to reduce the need for infrastructure scale up at bank end to cater the growing volumes of UPI small value transactions. UP] LITE is fast and seamless, as UPI PIN is not required to complete the transaction. In addition, UPI] LITE reduces the demand of availability of the issuer infrastructure for completing the transaction and hence provides better success rates. To grow UPI LITE and further enhance the customer experience, UPI Apps shall carry out the below actions:

### S17 — OC 151 - UPI AUTOPAY AFA limit enhancement and compliance, page 1

https://www.npci.org.in/uploads/OC_151_UPI_AUTOPAY_AFA_limit_enhancement_and_compliance_69994c07fd.pdf

3. For every UPI AUTOPAY mandate registration, pre-debit notification, execution, modification, pause, unpause and revoke transactions, Payer App and Issuer bank shall send standard SMS/ Notification to the user, listed in Annexure A.

### S18 — OC 151 - UPI AUTOPAY AFA limit enhancement and compliance, page 1

https://www.npci.org.in/uploads/OC_151_UPI_AUTOPAY_AFA_limit_enhancement_and_compliance_69994c07fd.pdf

i. Payer Apps shall capture UPI PIN as an AFA, if the UPI AUTOPAY execution amount is more than 15,000/-, whereas process the execution without AFA for the transaction amount less than or equal to 15,000/-. 1001A, The Capital, B Wing, 10th Fioor, Bandra Kurla Complex, Bandra(E), Mumbai 4O0 O51. T: +9122 40009100 F: +91 22 40009101 contact@npci.org.in www.npci.org.in CIN:U74990MH2008NPL189067

## Automated review limitations

{
  "coverage": {
    "status": "issues_flagged",
    "findings": [
      {
        "kind": "possible_conflict",
        "reason": "The answer states that UPI OC169 introduced a per transaction limit of ₹500 (Draft 1). However, evidence S15.1 from document 2025-OC-169A (dated 2025-02-27) explicitly states that the existing limit was ₹500 and the *new* enhanced limit is now ₹1,000. The answer fails to mention this subsequent enhancement or the current applicable limit of ₹1,000 found in S15.1, presenting only the 2023 limit as if it were the final state without acknowledging the update in S15.",
        "evidence_ids": [
          "S1.1",
          "S15.1"
        ],
        "quotes": [
          {
            "citation": "S1",
            "quote": "NPCI/UPI/OC No. 169/2023-24 31st August 2023 To All Member-Unified Payments Interface (UPI) Dear Madam/Sir, **Subject: Enhancement in UPI LITE transaction limit to ₹500** UPI LITE has been designed to play a vital role in reducing infrastructure load on the Core Banking System of the banks. This feature has been making the small value transactions faster and highly reliable for transaction value below ₹200. As per the latest circular issued by RBI on 24th August, 2023 vide Circular No: RBI/2023-24/57 CO.DPSS.POLC.No.S526/02-14-003/2023-24 with subject ‘Enhancing transaction limits for Small Value Digital Payments in Offline Mode’, the upper limit of an offline payment transaction is now increased from ₹200 to ₹500. In view of the above, the per transaction value limit for UPI LITE (Purpose code 44 - Online and 45 - Offline) has now been enhanced to ₹500. The details are as below: | UPI LITE Limit | Previous Limit | New Limit | |---|---|---| | Per Transaction | ₹200 | ₹500 | | Max balance in UPI lite account | ₹2000 | ₹2000 (No change) | The existing UPI pricing shall be applicable for transaction amount ₹201-₹500 for both P2P and P2M transactions. With reference to the above, Member Banks (Payee PSP), Third Party App providers (TPAPs), Merchants and other payment providers are requested to take note of the above enhancement"
          },
          {
            "citation": "S15",
            "quote": "1. As per the latest notification issued by RBI on 4th December 2024 vide circular no. RBI/2021-22/146 CO.DPSS.POLC.No.S1264/02-14-003/2021-2022 with subject ‘Framework for Facilitating Small Value Digital Payments in Offline Mode’, for UPI LITE, the enhanced limits shall be ₹1,000 per transaction with ₹5,000 being the total limit. Replenishment of used limit shall be allowed only in online mode with AFA. Customer will further have the option to set Auto Top-up for limit replenishment as per NPCI circular, ‘Introduction of Auto Top-up on UPI LITE’, vide No. NPCI/UPI/OC No. 205/2024-25, dated 27th August 2024. The details of the LITE limits are as below: | Description | UPI LITE — Existing | UPI LITE — New | UPI LITE X (Offline) — No Change | |---|---|---|---| | Per Transaction Limit | ₹500 | ₹1000 | ₹500 | | Total Limit at any point in time | ₹2000 | ₹5000 | ₹2000 | The new limits shall apply to and govern all existing NPCI circulars pertaining to UPI LITE limit (Annexure A). All the members are required to make the necessary changes pertaining to limit increase immediately."
          }
        ]
      },
      {
        "kind": "scope_unclear",
        "reason": "The answer claims the enhancement applied to P2P and P2M transactions for amounts between ₹201 and ₹500 (Draft 3). While S10.1 supports the range, the answer does not clarify if this applies to *all* UPI LITE transactions or only specific purpose codes (44/45) mentioned in Draft 1, nor does it address the distinction between online and offline modes which are treated differently in later documents like S15.1.",
        "evidence_ids": [
          "S1.1",
          "S10.1",
          "S15.1"
        ],
        "quotes": [
          {
            "citation": "S1",
            "quote": "NPCI/UPI/OC No. 169/2023-24 31st August 2023 To All Member-Unified Payments Interface (UPI) Dear Madam/Sir, **Subject: Enhancement in UPI LITE transaction limit to ₹500** UPI LITE has been designed to play a vital role in reducing infrastructure load on the Core Banking System of the banks. This feature has been making the small value transactions faster and highly reliable for transaction value below ₹200. As per the latest circular issued by RBI on 24th August, 2023 vide Circular No: RBI/2023-24/57 CO.DPSS.POLC.No.S526/02-14-003/2023-24 with subject ‘Enhancing transaction limits for Small Value Digital Payments in Offline Mode’, the upper limit of an offline payment transaction is now increased from ₹200 to ₹500. In view of the above, the per transaction value limit for UPI LITE (Purpose code 44 - Online and 45 - Offline) has now been enhanced to ₹500. The details are as below: | UPI LITE Limit | Previous Limit | New Limit | |---|---|---| | Per Transaction | ₹200 | ₹500 | | Max balance in UPI lite account | ₹2000 | ₹2000 (No change) | The existing UPI pricing shall be applicable for transaction amount ₹201-₹500 for both P2P and P2M transactions. With reference to the above, Member Banks (Payee PSP), Third Party App providers (TPAPs), Merchants and other payment providers are requested to take note of the above enhancement"
          },
          {
            "citation": "S10",
            "quote": "₹201-₹500 for both P2P and P2M transactions. With reference to the above, Member Banks (Payee PSP), Third Party App providers (TPAPs), Merchants and other payment providers are requested to take note of the above enhancement and undertake requisite changes on the App & application systems. Members are requested to make the necessary changes with immediate effect. Yours sincerely, SD/- Kunal Kalawatia Chief of Products"
          },
          {
            "citation": "S15",
            "quote": "1. As per the latest notification issued by RBI on 4th December 2024 vide circular no. RBI/2021-22/146 CO.DPSS.POLC.No.S1264/02-14-003/2021-2022 with subject ‘Framework for Facilitating Small Value Digital Payments in Offline Mode’, for UPI LITE, the enhanced limits shall be ₹1,000 per transaction with ₹5,000 being the total limit. Replenishment of used limit shall be allowed only in online mode with AFA. Customer will further have the option to set Auto Top-up for limit replenishment as per NPCI circular, ‘Introduction of Auto Top-up on UPI LITE’, vide No. NPCI/UPI/OC No. 205/2024-25, dated 27th August 2024. The details of the LITE limits are as below: | Description | UPI LITE — Existing | UPI LITE — New | UPI LITE X (Offline) — No Change | |---|---|---|---| | Per Transaction Limit | ₹500 | ₹1000 | ₹500 | | Total Limit at any point in time | ₹2000 | ₹5000 | ₹2000 | The new limits shall apply to and govern all existing NPCI circulars pertaining to UPI LITE limit (Annexure A). All the members are required to make the necessary changes pertaining to limit increase immediately."
          }
        ]
      }
    ],
    "basis": "Automated same-model review of supplied evidence only; not exhaustive or independent verification."
  },
  "withheld": [],
  "warnings": [
    "Coverage is limited to the imported snapshot. Issue dates are not effective dates. OCR text may contain errors; verify figures and tables against the original.",
    "Some evidence was omitted by the passage/character budget. Coverage is partial.",
    "Imported document metadata and extraction remain unverified; consult the original PDFs. Unknown issue dates are excluded when using an issue-date cutoff.",
    "Claims are automatically checked against cited excerpts. This is not independent expert verification. Uncertain or unsupported claims are withheld for review.",
    "Citation IDs are validated. Whether each citation supports its claim still requires review.",
    "The answer may omit a material qualification or contain an unresolved difference in scope. Inspect the evidence review below."
  ]
}