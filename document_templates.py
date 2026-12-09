"""
Legal Document Drafter & Notice Templates Studio
Provides statutory-compliant legal notice templates across Indian legal statutes:
- Transfer of Property Act 1882 (Tenancy deposit refund & Section 106 Eviction)
- Payment of Wages Act 1936 & Industrial Disputes Act 1947 (Unpaid salary demand)
- Consumer Protection Act 2019 (Defective goods & service deficiency)
- Indian Contract Act 1872 (Breach of contract & compensation, Mutual NDA)
- Negotiable Instruments Act 1881 (Section 138 Cheque Bounce Statutory Demand)
- Right to Information Act 2005 (RTI 6(1) Public Information request)
- Bharatiya Nyaya Sanhita 2023 & IT Act (Cease and Desist for Defamation/Harassment)
- Insurance Ombudsman Rules 2017 (Insurance Repudiation Grievance Escalation)
"""

from typing import Dict, Any, List
from datetime import datetime

DOCUMENT_TEMPLATES: Dict[str, Dict[str, Any]] = {
    "tenancy_deposit": {
        "id": "tenancy_deposit",
        "title": "Legal Notice for Refund of Tenancy Security Deposit",
        "category": "Property Law",
        "statute": "Section 108 of Transfer of Property Act, 1882",
        "notice_period": "15 Days",
        "fields": [
            {"name": "sender_name", "label": "Your Full Name (Tenant)", "placeholder": "e.g. Rahul Sharma", "required": True},
            {"name": "sender_address", "label": "Your Current Address", "placeholder": "e.g. Flat 302, Green Park, New Delhi", "required": True},
            {"name": "recipient_name", "label": "Landlord / Owner Name", "placeholder": "e.g. Vikram Singhania", "required": True},
            {"name": "recipient_address", "label": "Landlord Address / Rental Property Address", "placeholder": "e.g. 14 Sector 12, Gurgaon", "required": True},
            {"name": "deposit_amount", "label": "Security Deposit Amount (₹)", "placeholder": "e.g. 60,000", "required": True},
            {"name": "vacate_date", "label": "Date Premises Vacated & Handed Over", "placeholder": "e.g. 15th September 2026", "required": True},
            {"name": "tenancy_duration", "label": "Tenancy Period", "placeholder": "e.g. 1st October 2025 to 15th September 2026", "required": False}
        ]
    },
    "salary_recovery": {
        "id": "salary_recovery",
        "title": "Statutory Demand Notice for Unpaid Wages & Experience Certificate",
        "category": "Employment & Labour Law",
        "statute": "Section 15 of Payment of Wages Act 1936 & Industrial Disputes Act 1947",
        "notice_period": "15 Days",
        "fields": [
            {"name": "sender_name", "label": "Employee Name", "placeholder": "e.g. Priya Nair", "required": True},
            {"name": "sender_address", "label": "Your Residential Address", "placeholder": "e.g. B-401, Indiranagar, Bengaluru", "required": True},
            {"name": "recipient_name", "label": "Company / Employer Name", "placeholder": "e.g. TechSol Private Limited, through its Managing Director", "required": True},
            {"name": "recipient_address", "label": "Registered Company Address", "placeholder": "e.g. Cyber City, Phase 2, Gurugram", "required": True},
            {"name": "designation", "label": "Your Designation / Role", "placeholder": "e.g. Senior Software Engineer", "required": True},
            {"name": "unpaid_amount", "label": "Total Unpaid Salary / Dues (₹)", "placeholder": "e.g. 1,45,000", "required": True},
            {"name": "period_of_dues", "label": "Months / Period of Unpaid Dues", "placeholder": "e.g. August 2026 and September 2026", "required": True},
            {"name": "last_working_day", "label": "Last Working Day / Relieving Date", "placeholder": "e.g. 30th September 2026", "required": True}
        ]
    },
    "cheque_bounce": {
        "id": "cheque_bounce",
        "title": "Statutory Demand Notice for Dishonoured Cheque (Section 138 NI Act)",
        "category": "Contract Law",
        "statute": "Section 138 of Negotiable Instruments Act, 1881",
        "notice_period": "15 Days Mandatory Statutory Window",
        "fields": [
            {"name": "sender_name", "label": "Payee / Creditor Full Name", "placeholder": "e.g. Rajesh Khurana", "required": True},
            {"name": "sender_address", "label": "Payee Residential / Office Address", "placeholder": "e.g. 88 Nehru Place, New Delhi", "required": True},
            {"name": "recipient_name", "label": "Drawer / Debtor Full Name", "placeholder": "e.g. Arvind Mehta", "required": True},
            {"name": "recipient_address", "label": "Drawer Residential / Office Address", "placeholder": "e.g. 21 Alkapuri, Vadodara", "required": True},
            {"name": "cheque_number", "label": "Cheque Number", "placeholder": "e.g. 049812", "required": True},
            {"name": "cheque_date", "label": "Date on Cheque", "placeholder": "e.g. 10th October 2026", "required": True},
            {"name": "cheque_amount", "label": "Cheque Amount (₹)", "placeholder": "e.g. 2,50,000", "required": True},
            {"name": "drawee_bank", "label": "Bank Name & Branch of Cheque", "placeholder": "e.g. HDFC Bank, Connaught Place Branch", "required": True},
            {"name": "return_memo_date", "label": "Bank Return Memo Date", "placeholder": "e.g. 18th October 2026", "required": True},
            {"name": "return_reason", "label": "Reason for Dishonour", "placeholder": "e.g. Funds Insufficient", "required": True}
        ]
    },
    "consumer_defect": {
        "id": "consumer_defect",
        "title": "Legal Notice for Defective Goods & Deficiency of Service",
        "category": "Consumer Protection Law",
        "statute": "Sections 2(7), 35, and 84 of Consumer Protection Act, 2019",
        "notice_period": "15 Days",
        "fields": [
            {"name": "sender_name", "label": "Consumer Full Name", "placeholder": "e.g. Amit Patel", "required": True},
            {"name": "sender_address", "label": "Consumer Postal Address", "placeholder": "e.g. 12 Navrangpura, Ahmedabad", "required": True},
            {"name": "recipient_name", "label": "Merchant / Manufacturer / Platform Name", "placeholder": "e.g. RetailCorp India Pvt Ltd", "required": True},
            {"name": "recipient_address", "label": "Merchant / Company Address", "placeholder": "e.g. Corporate Tower, Bandra Kurla Complex, Mumbai", "required": True},
            {"name": "product_name", "label": "Product / Service Purchased", "placeholder": "e.g. 55-inch Ultra HD Smart LED TV (Model X90)", "required": True},
            {"name": "order_invoice", "label": "Invoice Number & Purchase Date", "placeholder": "e.g. INV-2026-9981 dated 10 August 2026", "required": True},
            {"name": "purchase_amount", "label": "Purchase Price Paid (₹)", "placeholder": "e.g. 54,999", "required": True},
            {"name": "defect_description", "label": "Description of Defect / Grievance", "placeholder": "e.g. Display stopped functioning within 10 days of delivery, repeated service requests ignored.", "required": True}
        ]
    },
    "contract_breach": {
        "id": "contract_breach",
        "title": "Legal Demand Notice for Breach of Contract & Commercial Damages",
        "category": "Contract Law",
        "statute": "Sections 73 & 74 of the Indian Contract Act, 1872",
        "notice_period": "15 Days",
        "fields": [
            {"name": "sender_name", "label": "Aggrieved Party / Business Name", "placeholder": "e.g. Apex Marketing Solutions LLP", "required": True},
            {"name": "sender_address", "label": "Principal Business Address", "placeholder": "e.g. Connaught Place, New Delhi", "required": True},
            {"name": "recipient_name", "label": "Defaulting Party / Vendor Name", "placeholder": "e.g. Horizon Logistics & Services", "required": True},
            {"name": "recipient_address", "label": "Defaulting Party Address", "placeholder": "e.g. Industrial Area Phase 1, Noida", "required": True},
            {"name": "agreement_details", "label": "Agreement Name & Date", "placeholder": "e.g. Service Level Agreement dated 1st January 2026", "required": True},
            {"name": "breach_details", "label": "Nature of Contractual Breach", "placeholder": "e.g. Failure to deliver specified software deliverables by the agreed milestone date.", "required": True},
            {"name": "claim_amount", "label": "Damages / Outstanding Amount (₹)", "placeholder": "e.g. 3,50,000", "required": True}
        ]
    },
    "cease_desist": {
        "id": "cease_desist",
        "title": "Cease and Desist Notice for Defamation, Slander & Online Harassment",
        "category": "Cyber Law & Criminal Law",
        "statute": "Section 356 Bharatiya Nyaya Sanhita 2023 & Section 66E IT Act 2000",
        "notice_period": "7 Days Urgent Action Window",
        "fields": [
            {"name": "sender_name", "label": "Aggrieved Individual / Company Name", "placeholder": "e.g. Dr. Kavita Deshmukh", "required": True},
            {"name": "sender_address", "label": "Address of Aggrieved Party", "placeholder": "e.g. 15 Shivaji Park, Dadar, Mumbai", "required": True},
            {"name": "recipient_name", "label": "Offending Party / Publisher Name", "placeholder": "e.g. Suresh Varma / @handle", "required": True},
            {"name": "recipient_address", "label": "Offender Address / Digital Handle / Email", "placeholder": "e.g. 402 Linking Road, Bandra / suresh@example.com", "required": True},
            {"name": "platform_name", "label": "Medium / Platform of Defamation", "placeholder": "e.g. LinkedIn, Twitter/X, and WhatsApp public groups", "required": True},
            {"name": "defamatory_content", "label": "Summary of False & Malicious Statements", "placeholder": "e.g. Fabricated allegations of financial embezzlement and professional incompetence.", "required": True}
        ]
    },
    "tenant_eviction": {
        "id": "tenant_eviction",
        "title": "Landlord's Statutory Notice to Vacate Leased Premises",
        "category": "Property Law",
        "statute": "Section 106 of Transfer of Property Act, 1882",
        "notice_period": "15 Days Statutory Notice",
        "fields": [
            {"name": "sender_name", "label": "Landlord / Property Owner Name", "placeholder": "e.g. Harish Chandra Goel", "required": True},
            {"name": "sender_address", "label": "Landlord Residential Address", "placeholder": "e.g. 10 Civil Lines, Jaipur", "required": True},
            {"name": "recipient_name", "label": "Tenant Name", "placeholder": "e.g. Deepak Joshi", "required": True},
            {"name": "property_address", "label": "Leased Premises Address", "placeholder": "e.g. First Floor, B-12 Malviya Nagar, Jaipur", "required": True},
            {"name": "lease_expiry_date", "label": "Lease Expiry Date / Month-to-Month Basis", "placeholder": "e.g. 31st October 2026", "required": True},
            {"name": "default_grounds", "label": "Grounds for Termination", "placeholder": "e.g. Expiry of lease agreement / continuous default in monthly rent for 3 months.", "required": True}
        ]
    },
    "rti_application": {
        "id": "rti_application",
        "title": "Formal Application Under Section 6(1) of Right to Information Act",
        "category": "Constitutional & Civil Rights",
        "statute": "Section 6(1) of Right to Information Act, 2005",
        "notice_period": "30 Days Statutory Deadline",
        "fields": [
            {"name": "sender_name", "label": "Applicant Full Name", "placeholder": "e.g. Sandeep Varma", "required": True},
            {"name": "sender_address", "label": "Applicant Mailing Address", "placeholder": "e.g. House No 45, Civil Lines, Jaipur", "required": True},
            {"name": "recipient_name", "label": "Public Information Officer (PIO) / Department", "placeholder": "e.g. The Central Public Information Officer (CPIO), Municipal Corporation", "required": True},
            {"name": "recipient_address", "label": "Public Authority Office Address", "placeholder": "e.g. Civic Centre, Minto Road, New Delhi", "required": True},
            {"name": "information_requested", "label": "Specific Information / Certified Copies Sought", "placeholder": "e.g. Certified copies of the road repair tender sanctions and inspection reports for Ward 12 executed between Jan 2026 and June 2026.", "required": True},
            {"name": "fee_details", "label": "Application Fee Details (₹10)", "placeholder": "e.g. Postal Order No. 45G 109823 dated 25th October 2026 for ₹10 / Online Payment UTR", "required": True}
        ]
    },
    "nda_agreement": {
        "id": "nda_agreement",
        "title": "Mutual Non-Disclosure & Confidentiality Agreement (NDA)",
        "category": "Corporate, Startup & Business Law",
        "statute": "Indian Contract Act, 1872 & Trade Secrets Jurisprudence",
        "notice_period": "Contractual Binding Instrument",
        "fields": [
            {"name": "sender_name", "label": "Party A Full Legal / Company Name", "placeholder": "e.g. CloudTech Innovations Pvt Ltd", "required": True},
            {"name": "sender_address", "label": "Party A Principal Address", "placeholder": "e.g. 5th Floor, Cyber Towers, Hitec City, Hyderabad", "required": True},
            {"name": "recipient_name", "label": "Party B Full Legal / Company Name", "placeholder": "e.g. Nexa Digital Labs LLP", "required": True},
            {"name": "recipient_address", "label": "Party B Principal Address", "placeholder": "e.g. 102 MG Road, Bengaluru", "required": True},
            {"name": "purpose", "label": "Commercial Purpose of Discussions", "placeholder": "e.g. Evaluating a strategic technology partnership and software integration collaboration.", "required": True},
            {"name": "term_years", "label": "Confidentiality Duration (Years)", "placeholder": "e.g. 3 Years", "required": True}
        ]
    },
    "insurance_grievance": {
        "id": "insurance_grievance",
        "title": "Escalation Notice for Arbitrary Repudiation of Insurance Claim",
        "category": "Tax, Insurance & Motor Accidents",
        "statute": "Insurance Ombudsman Rules, 2017 & IRDAI Policyholder Protection Regulations",
        "notice_period": "15 Days Redressal Window",
        "fields": [
            {"name": "sender_name", "label": "Policyholder Full Name", "placeholder": "e.g. Meenakshi Sundaram", "required": True},
            {"name": "sender_address", "label": "Policyholder Address", "placeholder": "e.g. 24 Anna Salai, Chennai", "required": True},
            {"name": "recipient_name", "label": "Insurance Company Name", "placeholder": "e.g. Star Care Health Insurance Co. Ltd.", "required": True},
            {"name": "policy_number", "label": "Policy Number & Claim Number", "placeholder": "e.g. Policy # POL-2024-8871 / Claim # CLM-9912", "required": True},
            {"name": "claim_amount", "label": "Repudiated Claim Amount (₹)", "placeholder": "e.g. 2,85,000", "required": True},
            {"name": "hospital_details", "label": "Hospital & Treatment Details", "placeholder": "e.g. Apollo Hospital, Chennai - Emergency Laparoscopic Surgery", "required": True},
            {"name": "repudiation_reason", "label": "Arbitrary Reason Cited by Insurer", "placeholder": "e.g. Alleged pre-existing condition despite 4 years of continuous policy renewals without break.", "required": True}
        ]
    }
}


def generate_legal_notice(template_id: str, data: Dict[str, Any]) -> str:
    """Generate professionally formatted statutory legal notice or agreement ready to serve or print."""
    today = datetime.now().strftime("%d %B %Y")

    if template_id == "tenancy_deposit":
        return f"""REGISTERED POST WITH ACKNOWLEDGEMENT DUE (RPAD) / SPEED POST & EMAIL
DATE: {today}

TO:
{data.get('recipient_name', '[Landlord Name]')}
{data.get('recipient_address', '[Landlord Address]')}

FROM:
{data.get('sender_name', '[Tenant Name]')}
{data.get('sender_address', '[Tenant Address]')}

SUBJECT: FORMAL STATUTORY LEGAL DEMAND NOTICE UNDER SECTION 108 OF THE TRANSFER OF PROPERTY ACT, 1882 FOR IMMEDIATE REFUND OF SECURITY DEPOSIT OF ₹{data.get('deposit_amount', '0')}/-

Sir/Madam,

Under instructions from and on behalf of my client/myself, {data.get('sender_name')}, I hereby serve upon you this formal Statutory Legal Notice:

1. That the sender occupied the premises situated at {data.get('recipient_address')} as a bona fide lawful tenant during the tenancy period {data.get('tenancy_duration', 'duly specified in the rental agreement')}.

2. That at the inception of the tenancy, the sender deposited an interest-free refundable security deposit of ₹{data.get('deposit_amount', '0')}/- (Rupees only) with you, which was strictly repayable in full upon lawful vacation and peaceful handover of vacant possession.

3. That on {data.get('vacate_date', '[Date]')}, the sender peacefully vacated and handed over peaceful physical possession of the said premises, cleared all utility bills, electricity dues, and water charges without default, and surrendered the keys to your satisfaction.

4. That despite repeated requests, reminders, and calls, you have unlawfully and arbitrarily withheld the refund of the said security deposit of ₹{data.get('deposit_amount', '0')}/-, which amounts to unjust enrichment, criminal breach of trust under Section 316 of the Bharatiya Nyaya Sanhita (BNS) 2023, and violation of Section 108 of the Transfer of Property Act, 1882.

5. I HEREBY CALL UPON YOU to refund the entire security deposit of ₹{data.get('deposit_amount', '0')}/- along with interest at 18% per annum from the date of handover ({data.get('vacate_date')}) until realization, within 15 (FIFTEEN) DAYS of the receipt of this notice.

TAKE NOTICE that failure to comply within the stipulated 15 days will leave the sender with no alternative but to institute civil recovery proceedings (including Summary Suit under Order XXXVII CPC) as well as criminal complaints before the appropriate Court of competent jurisdiction entirely at your risk, costs, and consequences.

Yours faithfully,

_____________________________
{data.get('sender_name')}
Address: {data.get('sender_address')}
"""

    elif template_id == "salary_recovery":
        return f"""REGISTERED SPEED POST & REGISTERED CORPORATE EMAIL
DATE: {today}

TO:
{data.get('recipient_name', '[Company / Employer Name]')}
{data.get('recipient_address', '[Company Address]')}

FROM:
{data.get('sender_name', '[Employee Name]')}
{data.get('sender_address', '[Employee Address]')}

SUBJECT: STATUTORY LEGAL NOTICE UNDER PAYMENT OF WAGES ACT, 1936 AND INDUSTRIAL DISPUTES ACT, 1947 FOR UNLAWFUL WITHHOLDING OF EARNED SALARY OF ₹{data.get('unpaid_amount', '0')}/- AND EXPERIENCE CERTIFICATE

Sir/Madam,

Please take formal notice that:

1. The sender was employed with your esteemed organization as {data.get('designation', 'Employee')} and diligently served the organization up to the last working day on {data.get('last_working_day', '[Date]')}, fulfilling all notice period obligations and handover protocols.

2. That as per the terms of employment and mandatory statutory provisions of the Payment of Wages Act, 1936, the employer is legally obligated to clear all earned wages, allowances, and statutory benefits within 7 to 10 days of the wage period / separation.

3. That your organization has unlawfully withheld the earned salary amounting to ₹{data.get('unpaid_amount', '0')}/- for the period {data.get('period_of_dues', '[Period]')}, along with the Service Certificate / Relieving Letter.

4. That withholding an employee's legitimately earned remuneration constitutes an unfair labour practice and statutory default under Section 15 of the Payment of Wages Act, 1936 and applicable state Shops and Commercial Establishments legislation.

5. YOU ARE HEREBY CALLED UPON to release the full and final settlement amount of ₹{data.get('unpaid_amount', '0')}/- directly to the sender's bank account, along with the unconditional Relieving Letter and Experience Certificate, within 15 (FIFTEEN) DAYS of the receipt of this notice.

Failure to remit the payment within 15 days shall compel the sender to file formal complaints before the Deputy Labour Commissioner, National Industrial Tribunal, and initiate recovery proceedings under Section 33C(2) of the Industrial Disputes Act, 1947.

Yours sincerely,

_____________________________
{data.get('sender_name')}
Former {data.get('designation')}
"""

    elif template_id == "cheque_bounce":
        return f"""REGISTERED SPEED POST WITH ACKNOWLEDGEMENT DUE (RPAD)
DATE: {today}

TO:
{data.get('recipient_name', '[Drawer Name]')}
{data.get('recipient_address', '[Drawer Address]')}

FROM:
{data.get('sender_name', '[Payee Name]')}
{data.get('sender_address', '[Payee Address]')}

SUBJECT: STATUTORY DEMAND NOTICE UNDER SECTION 138 OF THE NEGOTIABLE INSTRUMENTS ACT, 1881 FOR DISHONOUR OF CHEQUE NO. {data.get('cheque_number', '------')} DATED {data.get('cheque_date', '------')} FOR AN AMOUNT OF ₹{data.get('cheque_amount', '0')}/-

Sir/Madam,

Under instructions from and on behalf of my client/myself, {data.get('sender_name')}, I hereby serve upon you this mandatory Statutory Legal Notice under Section 138 of the Negotiable Instruments Act, 1881:

1. That in discharge of your legally enforceable debt and liability towards the sender, you had drawn and issued a Cheque bearing No. {data.get('cheque_number')} dated {data.get('cheque_date')} for an amount of ₹{data.get('cheque_amount', '0')}/- (Rupees only) drawn on {data.get('drawee_bank', 'your bank')}.

2. That you had categorically assured the sender that the said cheque would be duly honoured upon presentation to your bankers.

3. That relying upon your representations, the sender presented the said cheque for encashment through their bankers. However, to the utter shock of the sender, the cheque was returned dishonoured and unpaid with the Bank Return Memo dated {data.get('return_memo_date', '[Date]')} with the remark: "{data.get('return_reason', 'Funds Insufficient')}".

4. That you dishonestly issued the said cheque knowing fully well that there were insufficient funds in your account, which constitutes an offence under Section 138 of the Negotiable Instruments Act, 1881 as well as cheating under Section 318 of Bharatiya Nyaya Sanhita, 2023.

5. I HEREBY CALL UPON YOU, through this Statutory Demand Notice, to make payment of the said cheque amount of ₹{data.get('cheque_amount', '0')}/- (Rupees only) to the sender within 15 (FIFTEEN) DAYS of the receipt of this notice.

PLEASE TAKE NOTE that if you fail to remit the payment within the statutory period of 15 days, my client will initiate criminal proceedings against you under Section 138 and Section 142 of the Negotiable Instruments Act, 1881 in the competent Criminal Court, where you shall be liable to be punished with imprisonment up to 2 (two) years, or with fine which may extend to twice the amount of the cheque, or with both, along with interim compensation under Section 143A.

Copy retained for legal record.

Yours faithfully,

_____________________________
{data.get('sender_name')}
Payee / Holder in Due Course
"""

    elif template_id == "consumer_defect":
        return f"""REGISTERED SPEED POST & CONSUMER GRIEVANCE NOTICE
DATE: {today}

TO:
{data.get('recipient_name', '[Merchant / Company Name]')}
{data.get('recipient_address', '[Company Address]')}

FROM:
{data.get('sender_name', '[Consumer Name]')}
{data.get('sender_address', '[Consumer Address]')}

SUBJECT: FORMAL STATUTORY NOTICE UNDER CONSUMER PROTECTION ACT, 2019 FOR DEFECT IN PRODUCT / DEFICIENCY OF SERVICE AND UNFAIR TRADE PRACTICE REGARDING {data.get('product_name', '[Product]')}

Sir/Madam,

1. That the sender is a bona fide consumer under Section 2(7) of the Consumer Protection Act, 2019, having purchased {data.get('product_name')} against Invoice / Order No. {data.get('order_invoice')} for a valuable consideration of ₹{data.get('purchase_amount', '0')}/-.

2. That the said product/service suffered from grave defects and deficiencies:
{data.get('defect_description', '[Defect Description]')}

3. That despite bringing the defect to your notice through repeated communications, you have failed and neglected to rectify the defect, provide a replacement, or issue a refund, which amounts to deficiency of service and unfair trade practice under Section 2(11) and 2(47) of the Consumer Protection Act, 2019.

4. YOU ARE HEREBY CALLED UPON to either replace the defective merchandise with a brand-new, defect-free unit or issue a 100% full refund of ₹{data.get('purchase_amount', '0')}/- along with interest at 12% p.a., within 15 DAYS of receipt of this notice.

Failure to resolve this grievance will compel the sender to file an online consumer complaint on e-Daakhil before the District Consumer Commission, claiming refund, product liability compensation under Section 84, and ₹50,000/- for harassment and mental agony.

Yours faithfully,

_____________________________
{data.get('sender_name')}
Consumer Complainant
"""

    elif template_id == "contract_breach":
        return f"""REGISTERED SPEED POST & COMMERCIAL LEGAL DEMAND NOTICE
DATE: {today}

TO:
{data.get('recipient_name', '[Defaulting Party Name]')}
{data.get('recipient_address', '[Defaulting Party Address]')}

FROM:
{data.get('sender_name', '[Aggrieved Party Name]')}
{data.get('sender_address', '[Aggrieved Party Address]')}

SUBJECT: NOTICE FOR MATERIAL BREACH OF {data.get('agreement_details', 'AGREEMENT')} AND DEMAND FOR DAMAGES UNDER SECTIONS 73 & 74 OF THE INDIAN CONTRACT ACT, 1872

Sir/Madam,

1. That you entered into a legally binding agreement: {data.get('agreement_details')} with the sender, agreeing to perform reciprocal commercial obligations.

2. That you have committed a willful and material breach of your covenants, specifically:
{data.get('breach_details', '[Breach Details]')}

3. That as a direct and proximate consequence of your default, the sender has suffered substantial financial damages, operational disruption, and losses assessed at ₹{data.get('claim_amount', '0')}/-.

4. Under Sections 73 and 74 of the Indian Contract Act, 1872, the party suffering from a breach of contract is entitled to receive compensation for any loss or damage caused to them thereby.

5. DEMAND IS HEREBY MADE upon you to cure the breach and pay the said damages of ₹{data.get('claim_amount', '0')}/- within 15 (FIFTEEN) DAYS of the receipt of this notice.

If you fail to make good the damages within 15 days, the sender shall initiate commercial legal proceedings, invoke arbitration clauses, or file a recovery suit under the Commercial Courts Act, 2015.

Yours faithfully,

_____________________________
{data.get('sender_name')}
Authorized Signatory
"""

    elif template_id == "cease_desist":
        return f"""REGISTERED SPEED POST & URGENT CEASE AND DESIST NOTICE
DATE: {today}

TO:
{data.get('recipient_name', '[Offender Name]')}
{data.get('recipient_address', '[Offender Address / Profile]')}

FROM:
{data.get('sender_name', '[Aggrieved Individual / Company]')}
{data.get('sender_address', '[Aggrieved Address]')}

SUBJECT: CEASE AND DESIST NOTICE FOR DEFAMATION, CHARACTER ASSASSINATION & HARASSMENT UNDER SECTION 356 BHARATIYA NYAYA SANHITA 2023 AND INFORMATION TECHNOLOGY ACT 2000

Sir/Madam,

1. That the sender is an esteemed individual/organization enjoying an unblemished reputation and goodwill in society and the professional community.

2. That you have unlawfully, maliciously, and without justification published, circulated, and broadcasted false, slanderous, and defamatory statements regarding the sender on {data.get('platform_name')}, specifically:
"{data.get('defamatory_content', '[Defamatory Statements]')}"

3. That these false allegations are per se defamatory, published with deliberate malice to damage the reputation, personal dignity, and standing of the sender in violation of Section 356 of Bharatiya Nyaya Sanhita, 2023 and the Information Technology Act.

4. YOU ARE HEREBY CALLED UPON TO:
(a) IMMEDIATELY CEASE AND DESIST from publishing, circulating, or uttering any further defamatory remarks concerning the sender;
(b) UNCONDITIONALLY REMOVE, delete, and take down all existing defamatory posts, videos, or messages across all digital platforms within 48 HOURS; and
(c) TENDER AN UNCONDITIONAL WRITTEN APOLOGY to the sender within 7 (SEVEN) DAYS.

TAKE NOTICE that upon failure to comply, criminal complaints for defamation and cyber harassment, as well as a Civil Suit for Damages of ₹25,00,000/- for injury to reputation, will be instituted against you without further reference.

Yours faithfully,

_____________________________
{data.get('sender_name')}
"""

    elif template_id == "tenant_eviction":
        return f"""REGISTERED POST WITH ACKNOWLEDGEMENT DUE (RPAD)
DATE: {today}

TO:
{data.get('recipient_name', '[Tenant Name]')}
Premises: {data.get('property_address', '[Rental Property Address]')}

FROM:
{data.get('sender_name', '[Landlord Name]')}
{data.get('sender_address', '[Landlord Address]')}

SUBJECT: NOTICE OF TERMINATION OF TENANCY UNDER SECTION 106 OF THE TRANSFER OF PROPERTY ACT, 1882 TO VACATE AND HAND OVER PEACEFUL POSSESSION OF THE PREMISES

Sir/Madam,

1. That you are currently occupying the premises situated at {data.get('property_address')} as a monthly tenant under lease/tenancy arrangement expiring on {data.get('lease_expiry_date', '[Date]')}.

2. That the sender is terminating your tenancy on the following grounds:
{data.get('default_grounds', '[Grounds for Termination]')}

3. In terms of Section 106 of the Transfer of Property Act, 1882, the sender hereby TERMINATES your monthly tenancy with effect from 15 (FIFTEEN) DAYS of the receipt of this statutory notice.

4. YOU ARE HEREBY CALLED UPON to quit, vacate, and hand over peaceful, vacant, and unencumbered physical possession of the said premises to the sender on or before the expiry of 15 days, clearing all unpaid electricity, water, and utility charges up to date.

TAKE NOTICE that if you fail to deliver vacant possession upon the expiry of 15 days, your occupation shall be deemed unauthorized and unlawful, and the sender shall institute a Suit for Eviction, recovery of mesne profits, and damages for unauthorized occupation.

Yours faithfully,

_____________________________
{data.get('sender_name')}
Owner / Landlord
"""

    elif template_id == "rti_application":
        return f"""APPLICATION UNDER SECTION 6(1) OF THE RIGHT TO INFORMATION ACT, 2005
DATE: {today}

TO:
The Central / State Public Information Officer (CPIO / SPIO),
{data.get('recipient_name', '[Public Authority Department]')}
{data.get('recipient_address', '[Department Address]')}

FROM:
{data.get('sender_name', '[Applicant Name]')}
Citizenship: Citizen of India
Address: {data.get('sender_address', '[Applicant Address]')}

1. PARTICULARS OF INFORMATION SOUGHT:
Under Section 6(1) of the Right to Information Act, 2005, please furnish certified true copies / information regarding the following:

{data.get('information_requested', '[Information Requested]')}

2. PERIOD TO WHICH INFORMATION PERTAINS: Recent / specified period.

3. STATUTORY TIMELINE:
As per Section 7(1) of the RTI Act, 2005, the requested information must be supplied within 30 (thirty) days from the date of receipt of this application. If the information sought concerns the life or liberty of a person, it shall be provided within 48 hours.

4. APPLICATION FEE:
The prescribed application fee of ₹10/- has been paid via: {data.get('fee_details', 'Postal Order / Online Payment')}.

5. CITIZEN DECLARATION:
I hereby declare that I am an Indian citizen and the information sought does not fall within the exemptions specified under Section 8 or 9 of the RTI Act, 2005.

Yours faithfully,

_____________________________
{data.get('sender_name')}
Applicant
"""

    elif template_id == "nda_agreement":
        return f"""MUTUAL NON-DISCLOSURE AND CONFIDENTIALITY AGREEMENT

THIS AGREEMENT is entered into on this {today}, by and between:

PARTY A:
{data.get('sender_name', '[Party A Name]')}, having its principal place of business at:
{data.get('sender_address', '[Party A Address]')}
(hereinafter referred to as the "Disclosing/Receiving Party")

AND

PARTY B:
{data.get('recipient_name', '[Party B Name]')}, having its principal place of business at:
{data.get('recipient_address', '[Party B Address]')}
(hereinafter referred to as the "Disclosing/Receiving Party")

WHEREAS both parties wish to engage in confidential commercial discussions regarding:
{data.get('purpose', '[Purpose of Discussions]')}

NOW THEREFORE, in consideration of the mutual covenants herein, the parties agree as follows:

1. DEFINITION OF CONFIDENTIAL INFORMATION:
"Confidential Information" means all non-public technical, business, financial, software, source code, customer, or proprietary data disclosed by either party to the other, whether orally or in tangible/electronic form, and marked as confidential or reasonably understood to be confidential.

2. OBLIGATIONS OF NON-DISCLOSURE:
Each party agrees: (a) to hold the other party's Confidential Information in strict confidence; (b) to use the same degree of care, but no less than reasonable care, to avoid disclosure; (c) to restrict disclosure solely to employees and advisors with a strict need-to-know who are bound by confidentiality obligations.

3. EXCLUSIONS:
Confidential Information does not include information that: (a) is or becomes publicly available without breach; (b) was already known to the recipient prior to disclosure; (c) is independently developed without reference to the confidential data; or (d) is required to be disclosed by applicable law or court order.

4. TERM:
This Agreement and the confidentiality obligations shall remain in force for a period of {data.get('term_years', '3 Years')} from the date of execution.

5. GOVERNING LAW & JURISDICTION:
This Agreement shall be governed by and construed in accordance with the laws of India. Any disputes arising hereunder shall be subject to the exclusive jurisdiction of the competent courts.

IN WITNESS WHEREOF, the parties hereto have executed this Agreement as of the date first above written.

FOR PARTY A:                              FOR PARTY B:
___________________________               ___________________________
Authorized Signatory:                     Authorized Signatory:
Name: {data.get('sender_name')}           Name: {data.get('recipient_name')}
"""

    elif template_id == "insurance_grievance":
        return f"""FORMAL GRIEVANCE NOTICE & CLAIM ESCALATION
DATE: {today}

TO:
The Grievance Redressal Officer (GRO),
{data.get('recipient_name', '[Insurance Company Name]')}
{data.get('policy_number', '[Policy Number]')}

FROM:
{data.get('sender_name', '[Policyholder Name]')}
{data.get('sender_address', '[Policyholder Address]')}

SUBJECT: FORMAL ESCALATION AGAINST ARBITRARY REPUDIATION OF CLAIM NO. {data.get('policy_number')} FOR ₹{data.get('claim_amount', '0')}/-

Sir/Madam,

1. That the sender is the bona fide holder of insurance policy: {data.get('policy_number')}, having paid all annual premiums regularly without default.

2. That the sender was hospitalized and underwent medical treatment at {data.get('hospital_details')} and incurred valid medical expenses amounting to ₹{data.get('claim_amount', '0')}/-.

3. That your claims department has wrongfully and arbitrarily repudiated the claim on the purported ground: "{data.get('repudiation_reason')}".

4. Under IRDAI Policyholder Protection Regulations and the Supreme Court ruling in Manmohan Nanda v. United India Assurance, insurers cannot mechanically repudiate genuine claims without establishing a direct causal nexus.

5. I HEREBY CALL UPON YOU to re-examine the claim file and approve the reimbursement of ₹{data.get('claim_amount', '0')}/- along with interest within 15 DAYS.

TAKE NOTICE that failure to settle the claim within 15 days will leave the sender with no choice but to escalate this complaint to the Insurance Ombudsman under Insurance Ombudsman Rules, 2017 and file for deficiency of service on e-Daakhil before the Consumer Commission.

Yours faithfully,

_____________________________
{data.get('sender_name')}
Policyholder
"""

    return "Document template not recognized."
