"""
Legal Knowledge Base, Precedents, Statutes, and Precedential Indices for AI Legal Advisor
Comprehensive coverage across 11 legal domains:
1. Property & Tenancy Law
2. Contract & Commercial Law
3. Employment & Labour Law
4. Consumer Protection Law
5. Family & Matrimonial Law
6. Cyber Law & Digital Fraud
7. Criminal Law & Police Procedures (BNS / BNSS / BSA 2023)
8. Corporate, Startup & Business Law
9. Constitutional, RTI & Civil Rights
10. Intellectual Property Rights (IPR)
11. Motor Vehicle Accidents, Tax & Special Statutes
"""

from typing import Dict, Any, List

LEGAL_CATEGORIES: Dict[str, Dict[str, Any]] = {
    "property": {
        "id": "cat-property",
        "name": "Property Law",
        "slug": "property",
        "icon": "🏠",
        "description": "Tenancy agreements, security deposits, eviction disputes, title verification, buying/selling, RERA delay, and partition.",
        "sample_questions": [
            "Can my landlord arbitrarily deduct my security deposit?",
            "Can a landlord evict a tenant by cutting water or electricity?",
            "What should I check before buying a property or flat?",
            "What can I do if a real estate builder delays possession of my flat (RERA)?",
            "How can ancestral property be divided among legal heirs after Vineeta Sharma?",
            "Can a senior citizen revoke a property gift deed given to children?"
        ]
    },
    "contract": {
        "id": "cat-contract",
        "name": "Contract Law",
        "slug": "contract",
        "icon": "📝",
        "description": "Breach of contract, drafting agreements, non-compete clauses, force majeure, NDAs, and Section 138 cheque bounce.",
        "sample_questions": [
            "What legal remedy do I have if someone breaches a contract with me?",
            "Is a post-employment non-compete clause legally enforceable in India?",
            "What is a Force Majeure clause and when can it be invoked?",
            "What is the statutory legal procedure if a cheque bounces (Section 138 NI Act)?",
            "Are verbal or oral agreements legally valid and enforceable?",
            "Are electronic contracts and e-signatures legally binding under IT Act?"
        ]
    },
    "employment": {
        "id": "cat-employment",
        "name": "Employment & Labour Law",
        "slug": "employment",
        "icon": "💼",
        "description": "Wrongful termination, unpaid salary, notice periods, severance pay, workplace harassment (POSH), PF, and gratuity calculations.",
        "sample_questions": [
            "Can my employer terminate me without notice or severance pay?",
            "What should I do if my company has not paid my salary?",
            "Can an employer refuse to give me a relieving letter or experience certificate?",
            "What are the employee rights under the POSH Act for workplace harassment?",
            "When does an employee become eligible for statutory gratuity and how is it calculated?",
            "Can an employer withhold my Provident Fund (PF) contributions?"
        ]
    },
    "consumer": {
        "id": "cat-consumer",
        "name": "Consumer Protection Law",
        "slug": "consumer",
        "icon": "🛡️",
        "description": "Defective goods, e-commerce refunds, deficient services, misleading advertisements, dark patterns, and e-Daakhil filing.",
        "sample_questions": [
            "What legal remedy do I have if an e-commerce website refuses a refund for a defective product?",
            "How do I file a consumer complaint online through e-Daakhil without hiring a lawyer?",
            "Can a hospital or airline be sued for deficiency of service and flight cancellation?",
            "What is product liability under the Consumer Protection Act 2019?",
            "What legal protections exist against dark patterns and deceptive e-commerce practices?",
            "How does the National Consumer Helpline (1915) work?"
        ]
    },
    "family": {
        "id": "cat-family",
        "name": "Family & Matrimonial Law",
        "slug": "family",
        "icon": "👨‍👩‍👧",
        "description": "Mutual consent divorce, cooling-off waiver, child custody, maintenance/alimony, domestic violence protection, wills, and succession.",
        "sample_questions": [
            "What is the procedure for mutual consent divorce and can the 6-month cooling-off period be waived?",
            "How is maintenance and alimony determined in family court per Supreme Court guidelines?",
            "What factors do courts consider when deciding child custody?",
            "How can a victim of domestic violence seek immediate legal protection and residence orders?",
            "What are the essential legal requirements to draft a legally valid Will?",
            "Do daughters have equal coparcenary rights in Hindu ancestral property?"
        ]
    },
    "cyber": {
        "id": "cat-cyber",
        "name": "Cyber Law & Digital Fraud",
        "slug": "cyber",
        "icon": "💻",
        "description": "UPI/banking fraud, helpline 1930, golden hour recovery, identity theft, deepfakes, cyberstalking, and DPDP Act 2023.",
        "sample_questions": [
            "Someone stole money via a fraudulent UPI transaction. What is the immediate golden hour legal procedure?",
            "What is the RBI Zero Liability policy for unauthorized electronic banking transactions?",
            "What should I do if someone creates a deepfake, blackmails, or harasses me online?",
            "How do I report identity theft, SIM swap, or a cloned social media account?",
            "What citizen rights and data privacy remedies exist under the DPDP Act 2023?"
        ]
    },
    "criminal": {
        "id": "cat-criminal",
        "name": "Criminal Law & Police Procedures",
        "slug": "criminal",
        "icon": "⚖️",
        "description": "Bharatiya Nyaya Sanhita (BNS 2023), BNSS 2023 arrest safeguards, Zero FIR, bailable vs non-bailable offences, anticipatory bail, and Section 482 quashing.",
        "sample_questions": [
            "What is a Zero FIR and what can I do if police refuse to register an FIR?",
            "What are my constitutional and legal rights if arrested or interrogated by police under BNSS?",
            "What is the difference between bailable and non-bailable offences?",
            "How can someone apply for anticipatory bail to prevent wrongful arrest?",
            "What is criminal cheating under Bharatiya Nyaya Sanhita (Section 318 BNS)?",
            "When can an innocent person petition High Court to quash a false FIR?"
        ]
    },
    "corporate": {
        "id": "cat-corporate",
        "name": "Corporate, Startup & Business Law",
        "slug": "corporate",
        "icon": "🏢",
        "description": "Company registration, MSME delayed payments (Samadhaan), founders agreements, ESOPs, director liability, and contracts.",
        "sample_questions": [
            "What legal remedy is available for delayed payments to MSMEs under MSME Samadhaan (45-day rule)?",
            "What are the essential clauses in a Founders Agreement and vesting schedule?",
            "What are the legal differences and tax implications between a Private Limited company and an LLP?",
            "What are director fiduciary duties and personal liabilities under Companies Act 2013?",
            "How does the insolvency and bankruptcy process (IBC) work for corporate debtors?"
        ]
    },
    "ipr": {
        "id": "cat-ipr",
        "name": "Intellectual Property Rights (IPR)",
        "slug": "ipr",
        "icon": "💡",
        "description": "Trademark registration, trademark infringement, copyright protection, software code licensing, patents, and trade secrets.",
        "sample_questions": [
            "How do I protect my brand name and logo through trademark registration?",
            "What is the legal difference between trademark infringement and passing off?",
            "How does copyright protection work for software, creative content, and YouTube videos?",
            "What constitutes fair use / fair dealing of copyrighted material in India?",
            "What is the procedure and patentability criteria for filing a patent?"
        ]
    },
    "constitutional": {
        "id": "cat-constitutional",
        "name": "Constitutional & Civil Rights",
        "slug": "constitutional",
        "icon": "📜",
        "description": "Fundamental rights (Articles 14, 19, 21), Right to Information (RTI Act), Writ Petitions, traffic checks, and Police Complaints Authority.",
        "sample_questions": [
            "How do I file an online RTI application and what is the deadline for response?",
            "What are my legal rights if stopped by traffic police for a vehicle check?",
            "What is a Writ Petition (Habeas Corpus, Mandamus, Certiorari) and when can you approach High Court / Supreme Court?",
            "What is Public Interest Litigation (PIL) and who has legal standing to file it?",
            "How do I file a complaint against police harassment before the Police Complaints Authority?"
        ]
    },
    "tax_motor": {
        "id": "cat-tax-motor",
        "name": "Tax, Insurance & Motor Accidents",
        "slug": "tax_motor",
        "icon": "🚗",
        "description": "Motor Accident Claims (MACT), Hit & Run compensation, Income Tax scrutiny notices (Section 148), GST appeals, and insurance rejection.",
        "sample_questions": [
            "How do I claim compensation for a motor vehicle accident before the MACT tribunal?",
            "What is the compensation procedure for hit-and-run road accident victims?",
            "What should I do if an insurance company wrongfully rejects my health or motor insurance claim?",
            "How do I respond to an Income Tax reassessment notice under Section 148A?",
            "What are the capital gains tax exemptions under Section 54 and 54F when selling property?"
        ]
    }
}

EMERGENCY_HELPLINES = {
    "cyber_fraud": {
        "name": "National Cyber Crime Reporting Helpline",
        "number": "1930",
        "portal": "https://cybercrime.gov.in",
        "action": "Call 1930 immediately within the first 2-4 hours (Golden Hour) to trigger inter-bank account freeze."
    },
    "consumer": {
        "name": "National Consumer Helpline (NCH)",
        "number": "1915 / 1800-11-4000",
        "portal": "https://consumerhelpline.gov.in (and https://edaakhil.nic.in)",
        "action": "Register official consumer complaint against defective goods or deficient services."
    },
    "women": {
        "name": "Women Helpline / Domestic Violence",
        "number": "1091 / 181 / 112",
        "portal": "https://ncw.nic.in",
        "action": "Emergency protection against domestic abuse, harassment, and violence."
    },
    "emergency": {
        "name": "National Emergency Unified Services",
        "number": "112",
        "portal": "https://112.gov.in",
        "action": "Immediate police, fire, or medical emergency assistance across India."
    },
    "msme": {
        "name": "MSME Samadhaan Delayed Payment Portal",
        "number": "011-23063288",
        "portal": "https://samadhaan.msme.gov.in",
        "action": "File statutory claim against buyers defaulting on payments beyond 45 days with compound interest."
    },
    "senior_citizens": {
        "name": "National Helpline for Senior Citizens (Elder Line)",
        "number": "14567",
        "portal": "https://elderline.dosje.gov.in",
        "action": "Assistance against abandonment, property coercion, and elder abuse."
    },
    "legal_aid": {
        "name": "National Legal Services Authority (NALSA Free Legal Aid)",
        "number": "15100",
        "portal": "https://nalsa.gov.in",
        "action": "Free legal aid and representation for marginalized citizens, women, workers, and undertrials."
    }
}

# -------------------------------------------------------------
# LANDMARK COURT PRECEDENTS & STATUTORY CASE LAW
# -------------------------------------------------------------

LANDMARK_PRECEDENTS_DATABASE: List[Dict[str, Any]] = [
    {
        "id": "prec-dkbasu",
        "case_name": "D.K. Basu v. State of West Bengal",
        "citation": "(1997) 1 SCC 416",
        "court": "Supreme Court of India",
        "year": 1997,
        "bench": "Justice Kuldip Singh & Justice A.S. Anand",
        "category": "Criminal Law & Police Procedures",
        "statutes_involved": ["Constitution of India (Articles 21 & 22)", "BNSS 2023 (Sections 35-47)", "CrPC 1973"],
        "facts_summary": "PIL filed by Executive Chairman of Legal Aid Services, West Bengal, highlighting the alarming rise of custodial deaths and torture in police custody.",
        "ratio_decidendi": "Custodial violence and torture violate the fundamental right to life under Article 21. The Supreme Court laid down 11 mandatory procedural safeguards to be observed by police during all arrests and interrogations.",
        "key_principles": [
            "Arresting officers must bear accurate, visible, and clear identification with name tags and designations.",
            "A memo of arrest must be prepared at the time of arrest, witnessed by at least one family member or respectable citizen.",
            "The arrested person has the right to inform a family member or friend within 8 to 12 hours of arrest.",
            "Medical examination of the arrestee must be conducted every 48 hours during detention.",
            "Right to consult an advocate of choice during interrogation (though not throughout)."
        ],
        "practical_application": "Whenever police threaten arbitrary arrest or custodial detention, invoke D.K. Basu guidelines. Non-compliance renders the arresting officer liable for departmental inquiry and contempt of court.",
        "tags": ["Arrest Rights", "Custodial Violence", "Police Safeguards", "Article 21"]
    },
    {
        "id": "prec-lalitakumari",
        "case_name": "Lalita Kumari v. Govt. of Uttar Pradesh",
        "citation": "(2014) 2 SCC 1",
        "court": "Supreme Court of India (Constitution Bench)",
        "year": 2014,
        "bench": "Chief Justice P. Sathasivam, Justices B.S. Chauhan, Ranjana Desai, Ranjan Gogoi & S.A. Bobde",
        "category": "Criminal Law & Police Procedures",
        "statutes_involved": ["BNSS 2023 Section 173", "CrPC Section 154"],
        "facts_summary": "A father filed a habeas corpus petition alleging police refused to register an FIR regarding his kidnapped minor daughter despite repeated visits.",
        "ratio_decidendi": "Registration of an FIR is MANDATORY under Section 154 CrPC (now Section 173 BNSS) if the complaint discloses the commission of a cognizable offence. Police officers have no discretion to refuse registration or delay by holding preliminary inquiries unless the category falls under strict exceptions.",
        "key_principles": [
            "Mandatory registration: Police cannot insist on preliminary inquiry for cognizable crimes like assault, theft, rape, or cheating.",
            "Preliminary inquiry permissible only in limited exceptions: matrimonial disputes, medical negligence, corruption, or cases with over 3 months delay.",
            "Preliminary inquiry must conclude strictly within 7-14 days.",
            "Delinquent officers who refuse to register an FIR face departmental action and criminal prosecution under Section 199 BNS."
        ],
        "practical_application": "If a police station refuses to file an FIR, submit a written complaint to Superintendent of Police (SP) under Section 173(4) BNSS or file a private complaint before Magistrate under Section 175(3) BNSS.",
        "tags": ["Mandatory FIR", "Cognizable Offence", "Police Duty", "Zero FIR"]
    },
    {
        "id": "prec-puttaswamy",
        "case_name": "Justice K.S. Puttaswamy (Retd.) v. Union of India",
        "citation": "(2017) 10 SCC 1",
        "court": "Supreme Court of India (9-Judge Constitution Bench)",
        "year": 2017,
        "bench": "9-Judge Bench led by Chief Justice J.S. Khehar",
        "category": "Constitutional & Civil Rights",
        "statutes_involved": ["Constitution of India (Articles 14, 19, 21)", "Information Technology Act 2000", "DPDP Act 2023"],
        "facts_summary": "Constitutional challenge to the mandatory Aadhaar biometric scheme on grounds that state surveillance violates individual privacy.",
        "ratio_decidendi": "Right to Privacy is an intrinsic part of the Right to Life and Personal Liberty guaranteed under Article 21, and part of the freedoms under Part III of the Constitution. Any state encroachment on privacy must satisfy the three-fold test of legality, legitimate state aim, and proportionality.",
        "key_principles": [
            "Privacy includes informational privacy, bodily integrity, and decisional autonomy.",
            "Data protection is a constitutional imperative; unauthorized data harvesting violates fundamental rights.",
            "Direct precursor to the Digital Personal Data Protection Act (DPDP Act) 2023.",
            "Overruled earlier archaic rulings in M.P. Sharma (1954) and Kharak Singh (1962)."
        ],
        "practical_application": "Can be cited in data breach disputes, unauthorized phone tapping, unlawful biometric demands by private entities, and online privacy violations.",
        "tags": ["Right to Privacy", "Aadhaar", "DPDP Act", "Fundamental Rights"]
    },
    {
        "id": "prec-arneshkumar",
        "case_name": "Arnesh Kumar v. State of Bihar",
        "citation": "(2014) 8 SCC 273",
        "court": "Supreme Court of India",
        "year": 2014,
        "bench": "Justices Chandramauli Kr. Prasad & Pinaki Chandra Ghose",
        "category": "Criminal Law & Police Procedures",
        "statutes_involved": ["Section 498A IPC / Section 85-86 BNS", "Section 41A CrPC / Section 35(3) BNSS"],
        "facts_summary": "Husband sought anticipatory bail in a matrimonial dispute where wife filed dowry harassment charges under Section 498A IPC.",
        "ratio_decidendi": "Arrest should not be automatic for offences punishable with imprisonment of 7 years or less. Police officers must first serve a notice of appearance under Section 41A CrPC (now Section 35(3) BNSS). Arrest can only be made if specific statutory necessity grounds exist, with recorded written reasons.",
        "key_principles": [
            "No automatic arrest for offences with sentence up to 7 years (including 498A, cheating, simple assault).",
            "Police must issue a formal Notice of Appearance directing the suspect to join inquiry.",
            "If the person complies with the notice, they cannot be arrested unless reasons are recorded in writing.",
            "Magistrates who mechanically authorize detention without inspecting arrest reasons face disciplinary action."
        ],
        "practical_application": "If faced with sudden criminal complaints or threats of arrest for commercial or matrimonial disputes, request a formal Section 35 BNSS appearance notice.",
        "tags": ["Section 41A Notice", "No Automatic Arrest", "Bail Safeguards", "Matrimonial Law"]
    },
    {
        "id": "prec-vineetasharma",
        "case_name": "Vineeta Sharma v. Rakesh Sharma",
        "citation": "(2020) 9 SCC 1",
        "court": "Supreme Court of India (3-Judge Bench)",
        "year": 2020,
        "bench": "Justices Arun Mishra, S. Abdul Nazeer & M.R. Shah",
        "category": "Family & Matrimonial Law",
        "statutes_involved": ["Hindu Succession Act, 1956 (Section 6)", "Hindu Succession (Amendment) Act, 2005"],
        "facts_summary": "Conflict of precedents regarding whether daughters can claim coparcenary rights in ancestral property if the father passed away before the 2005 amendment.",
        "ratio_decidendi": "Daughters possess equal coparcenary rights by birth in Hindu ancestral property under Section 6 of the Hindu Succession Act. It is not necessary that the coparcener father was alive on September 9, 2005. The right is retroactive and absolute.",
        "key_principles": [
            "A daughter becomes a coparcener by birth in the same manner as a son.",
            "Equal share, equal liabilities, and equal right to demand partition of ancestral property.",
            "Father's death prior to 2005 does not extinguish the daughter's rightful inheritance share.",
            "Only valid registered partitions executed before December 20, 2004 remain unaffected."
        ],
        "practical_application": "Daughters unlawfully denied partition or excluded from ancestral estate can file a suit for partition in civil court claiming equal share alongside male heirs.",
        "tags": ["Daughters Property Rights", "Ancestral Property", "Hindu Succession", "Partition Suit"]
    },
    {
        "id": "prec-amardeep",
        "case_name": "Amardeep Singh v. Harveen Kaur",
        "citation": "(2017) 8 SCC 746",
        "court": "Supreme Court of India",
        "year": 2017,
        "bench": "Justices A.K. Goel & U.U. Lalit",
        "category": "Family & Matrimonial Law",
        "statutes_involved": ["Hindu Marriage Act, 1955 (Section 13B(2))"],
        "facts_summary": "Parties living separately for over 8 years reached complete settlement and filed for mutual consent divorce, requesting waiver of the mandatory 6-month statutory waiting period.",
        "ratio_decidendi": "The statutory 6-month cooling-off period under Section 13B(2) of the Hindu Marriage Act is directory, not mandatory. Family courts have discretionary power to waive this period if all disputes have been settled and reconciliation is impossible.",
        "key_principles": [
            "Waiver criteria: parties separated for over 18 months, mediation has failed, alimony/custody settled.",
            "Reduces prolonged agony when marriage has broken down irretrievably.",
            "Waiver application can be filed 1 week after First Motion."
        ],
        "practical_application": "In mutual consent divorce where parties have already separated long term and settled finances, file an application for waiver of the 6-month period to obtain prompt divorce decree.",
        "tags": ["Mutual Consent Divorce", "Cooling-Off Waiver", "Section 13B", "Family Court"]
    },
    {
        "id": "prec-sarlaverma",
        "case_name": "Sarla Verma v. Delhi Transport Corporation",
        "citation": "(2009) 6 SCC 121",
        "court": "Supreme Court of India",
        "year": 2009,
        "bench": "Justices R.V. Raveendran & Lokeshwar Singh Panta",
        "category": "Tax, Insurance & Motor Accidents",
        "statutes_involved": ["Motor Vehicles Act, 1988 (Section 166)", "Fatal Accidents Act"],
        "facts_summary": "Deceased passed away in a road accident caused by DTC bus. Dispute regarding calculation of financial dependency and standardized multiplier.",
        "ratio_decidendi": "Standardized the multiplier method and deductions for personal expenses across India to ensure uniformity and predictability in motor accident compensation claims.",
        "key_principles": [
            "Multiplier scale standardized based on victim's age bracket (e.g. 18 for age 15-25, 17 for 26-30, down to 5 for over 65).",
            "Deduction for personal and living expenses: 1/3rd if 2-3 dependents, 1/4th if 4-6 dependents, 1/2 if bachelor.",
            "Addition for future prospects of income based on permanent employment status."
        ],
        "practical_application": "Foundation for calculating MACT claims. Use in our built-in MACT Calculator to arrive at fair settlement claims against insurance companies.",
        "tags": ["Motor Accident", "MACT Compensation", "Multiplier Formula", "Insurance Claim"]
    },
    {
        "id": "prec-pioneer",
        "case_name": "Pioneer Urban Land & Infrastructure Ltd. v. Govindan Raghavan",
        "citation": "(2019) 5 SCC 725",
        "court": "Supreme Court of India",
        "year": 2019,
        "bench": "Justices U.U. Lalit & Indu Malhotra",
        "category": "Consumer Protection Law",
        "statutes_involved": ["Consumer Protection Act, 1986 / 2019", "RERA 2016 Section 18"],
        "facts_summary": "Real estate builder delayed flat possession by over 3 years and argued that buyer is contractually bound to accept delayed possession with meager interest per builder-buyer agreement.",
        "ratio_decidendi": "A homebuyer cannot be compelled to accept possession of an apartment when there is an unreasonable delay. One-sided, unfair clauses in builder-buyer agreements constitute an unfair trade practice and are not binding on consumers.",
        "key_principles": [
            "Homebuyer has absolute right to seek full refund of entire deposited amount along with interest.",
            "Builder-buyer agreements drafted by developers containing heavily tilted penalty clauses are voidable.",
            "Delay exceeding 1-2 years beyond contractual date entitles consumer to full refund."
        ],
        "practical_application": "Aggrieved property buyers can approach State/National Consumer Commission (NCDRC) or RERA for full refund with 9-12% annual interest.",
        "tags": ["Builder Delay", "Homebuyer Rights", "RERA", "Unfair Trade Practice"]
    },
    {
        "id": "prec-shreyasinghal",
        "case_name": "Shreya Singhal v. Union of India",
        "citation": "(2015) 5 SCC 1",
        "court": "Supreme Court of India",
        "year": 2015,
        "bench": "Justices J. Chelameswar & Rohinton Fali Nariman",
        "category": "Cyber Law & Digital Fraud",
        "statutes_involved": ["Information Technology Act, 2000 (Section 66A & Section 79)", "Constitution of India Article 19(1)(a)"],
        "facts_summary": "Two girls were arrested under Section 66A of IT Act for posting comments on Facebook questioning the city shutdown following a politician's death.",
        "ratio_decidendi": "Section 66A of IT Act was struck down as unconstitutional for violating the fundamental right to free speech under Article 19(1)(a). The section was overbroad, vague, and created a chilling effect on legitimate online expression.",
        "key_principles": [
            "No one can be arrested under Section 66A IT Act for online posts or social media criticism.",
            "Intermediary liability: Platforms like Google and Twitter cannot be forced to remove content without a specific court order or government directive under Section 79.",
            "Discussion and advocacy cannot be treated as criminal incitement."
        ],
        "practical_application": "If police register an FIR quoting Section 66A IT Act, it is an illegal proceeding that must be immediately quashed with costs against the officers.",
        "tags": ["Section 66A", "Freedom of Speech", "Social Media Rights", "Intermediary Safe Harbor"]
    },
    {
        "id": "prec-cadila",
        "case_name": "Cadila Health Care Ltd. v. Cadila Pharmaceuticals Ltd.",
        "citation": "(2001) 5 SCC 73",
        "court": "Supreme Court of India",
        "year": 2001,
        "bench": "Justices B.N. Kirpal, K.G. Balakrishnan & Ashok Bhan",
        "category": "Intellectual Property Rights (IPR)",
        "statutes_involved": ["Trade Marks Act, 1999 (Sections 27, 28, 29)"],
        "facts_summary": "Dispute between two pharmaceutical manufacturers using deceptively similar brand names 'Falcigo' and 'Falcitab' for treating malaria.",
        "ratio_decidendi": "Laid down the decisive 7-point test for determining deceptive similarity and passing off in trademark law. In medicines, a stricter standard of similarity must be applied to prevent confusion.",
        "key_principles": [
            "Nature of marks (word, label, composite mark), degree of visual and phonetic resemblance.",
            "Nature of goods, class of purchasers, and degree of care likely to be exercised.",
            "Passing off action protects goodwill and prevents consumer deception.",
            "Prior use in commerce creates strong common law rights."
        ],
        "practical_application": "Vital for startups and brand owners protecting logos, product names, and combating counterfeiters or copycat competitors.",
        "tags": ["Trademark Infringement", "Passing Off", "Deceptive Similarity", "Brand Protection"]
    }
]

# -------------------------------------------------------------
# STATUTORY CODE CATALOG (ACTS & PRIMARY SECTIONS)
# -------------------------------------------------------------

STATUTES_INDEX: List[Dict[str, Any]] = [
    {
        "id": "stat-bns",
        "name": "Bharatiya Nyaya Sanhita (BNS), 2023",
        "enacted_year": 2023,
        "replaces": "Indian Penal Code (IPC), 1860",
        "domain": "Substantive Criminal Law",
        "key_sections": [
            {"sec": "Section 318", "title": "Cheating and dishonestly inducing delivery of property (replaces IPC 420)", "punishment": "Up to 7 years imprisonment + fine"},
            {"sec": "Section 303", "title": "Theft and aggravated theft (replaces IPC 379)", "punishment": "Up to 3 years imprisonment or community service"},
            {"sec": "Section 316", "title": "Criminal Breach of Trust (replaces IPC 406)", "punishment": "Up to 5 years imprisonment + fine"},
            {"sec": "Section 356", "title": "Defamation (replaces IPC 499/500)", "punishment": "Up to 2 years imprisonment or community service"},
            {"sec": "Section 85-86", "title": "Cruelty by husband or in-laws (replaces IPC 498A)", "punishment": "Up to 3 years imprisonment"}
        ]
    },
    {
        "id": "stat-bnss",
        "name": "Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023",
        "enacted_year": 2023,
        "replaces": "Code of Criminal Procedure (CrPC), 1973",
        "domain": "Procedural Criminal Law & Police Powers",
        "key_sections": [
            {"sec": "Section 35", "title": "Arrest notice of appearance (replaces CrPC 41A)", "rule": "Mandatory notice before arrest for offences up to 7 years"},
            {"sec": "Section 173", "title": "Mandatory FIR & Zero FIR registration", "rule": "FIR can be lodged irrespective of territorial jurisdiction"},
            {"sec": "Section 482", "title": "Direction for grant of bail to person apprehending arrest (Anticipatory Bail)", "rule": "Filed before Sessions Court or High Court"},
            {"sec": "Section 528", "title": "Inherent powers of High Court to prevent abuse of process (replaces CrPC 482)", "rule": "Quashing of frivolous FIRs and criminal proceedings"}
        ]
    },
    {
        "id": "stat-dpdp",
        "name": "Digital Personal Data Protection (DPDP) Act, 2023",
        "enacted_year": 2023,
        "replaces": "Information Technology (SPDI) Rules, 2011",
        "domain": "Data Privacy & Digital Citizen Rights",
        "key_sections": [
            {"sec": "Section 6", "title": "Free, informed, and unconditional consent", "rule": "Clear notice in 22 scheduled languages before collecting data"},
            {"sec": "Section 11", "title": "Right of Data Principal to access, correct, and erase data", "rule": "Data Fiduciaries must delete data when purpose is fulfilled"},
            {"sec": "Section 33", "title": "Financial penalties for data breach", "rule": "Penalties up to ₹250 Crores for failure to safeguard user data"}
        ]
    },
    {
        "id": "stat-cpa",
        "name": "Consumer Protection Act, 2019",
        "enacted_year": 2019,
        "replaces": "Consumer Protection Act, 1986",
        "domain": "Consumer Rights & Product Liability",
        "key_sections": [
            {"sec": "Section 2(7)", "title": "Consumer Definition", "rule": "Covers both offline buyers and online e-commerce transactions"},
            {"sec": "Section 35", "title": "Manner of filing complaint", "rule": "Can be filed online via e-Daakhil in complainant's own district"},
            {"sec": "Section 84-87", "title": "Product Liability", "rule": "Strict liability on manufacturer and marketplace seller for defective goods"}
        ]
    },
    {
        "id": "stat-ni",
        "name": "Negotiable Instruments Act, 1881",
        "enacted_year": 1881,
        "replaces": "N/A",
        "domain": "Cheque Dishonour & Commercial Instruments",
        "key_sections": [
            {"sec": "Section 138", "title": "Dishonour of Cheque for Insufficiency of Funds", "rule": "Mandatory 30-day notice, 15-day cure, penalty up to 2x cheque amount or 2 yrs jail"},
            {"sec": "Section 143A", "title": "Power to direct Interim Compensation", "rule": "Court may order drawer to pay up to 20% of cheque amount during trial"},
            {"sec": "Section 142", "title": "Territorial Jurisdiction", "rule": "Trial held where payee maintains their bank account"}
        ]
    }
]

# -------------------------------------------------------------
# EXPANDED LEGAL TOPICS DATABASE (50+ RICH STATUTORY TOPICS)
# -------------------------------------------------------------

LEGAL_TOPICS_DATABASE: List[Dict[str, Any]] = [
    # --- PROPERTY LAW ---
    {
        "id": "prop-01",
        "category": "Property Law",
        "keywords": ["security deposit", "rent deposit", "landlord deduction", "tenant refund", "wear and tear", "repainting charges"],
        "question": "Can my landlord arbitrarily deduct money from my security deposit for repainting or normal wear and tear?",
        "answer": "No. Under Indian tenancy jurisprudence and the Transfer of Property Act 1882, security deposits are held in fiduciary trust and cannot be deducted for ordinary wear and tear. Landlords are only entitled to make deductions for actual, documented damage or unpaid utility bills.",
        "simple_explanation": "Normal fading of wall paint, minor nail holes, or natural aging of fixtures is the landlord's maintenance responsibility. Landlords cannot treat security deposits as a windfall or arbitrarily deduct repainting costs unless expressly stipulated with invoices.",
        "important_points": [
            "Fiduciary obligation: Landlords hold security deposits in trust and must return the balance within 15 to 30 days of vacating.",
            "Ordinary wear and tear: Fading paint and minor scuffs are normal depreciation and cannot be billed to the outgoing tenant.",
            "Itemized receipts: Any deduction must be supported by authentic vendor receipts and itemized proof of actual damage caused by negligence.",
            "Move-out inspection: Always demand a written joint move-out inspection handover signoff on the day keys are handed over."
        ],
        "next_steps": [
            "Send a written demand via email or WhatsApp requesting the full refund with a 7-day timeline.",
            "Draft and serve a formal Statutory Legal Demand Notice giving 15 days notice under Transfer of Property Act Section 108.",
            "If unpaid, file a summary recovery suit under Order 37 of the CPC or approach the local Rent Controller / Tenancy Tribunal."
        ],
        "sources": [
            "Transfer of Property Act, 1882 (Section 108(B) - Rights and Liabilities of Lessor)",
            "Model Tenancy Act, 2021 (Section 13 - Security Deposit rules)",
            "Delhi Rent Control Act / State Tenancy Acts"
        ],
        "confidence": 98
    },
    {
        "id": "prop-02",
        "category": "Property Law",
        "keywords": ["eviction", "landlord cut electricity", "disconnect water", "forceful eviction", "tenant lock out", "illegal eviction"],
        "question": "Can a landlord forcefully evict a tenant by cutting electricity, disconnecting water, or changing locks?",
        "answer": "Absolutely not. Disconnecting essential supplies such as electricity and water or forcefully locking out a tenant is completely illegal in India. Even if the tenant defaults on rent or the lease has expired, a landlord can only recover possession through due process of law by filing an eviction petition.",
        "simple_explanation": "A landlord cannot take the law into their own hands. Depriving a tenant of water or electricity is a punishable civil wrong and a criminal offence.",
        "important_points": [
            "Essential services protection: Cutting electricity or water violates fundamental rights and state tenancy enactments.",
            "Due process mandatory: The Supreme Court has repeatedly held that even a trespasser cannot be evicted by force without judicial decree.",
            "Police complaint: Tenants can immediately approach the local police station to register a complaint for criminal trespass and wrongful restraint.",
            "Injunction relief: Civil courts grant emergency temporary injunctions (Stay Orders) under Order 39 Rules 1 & 2 CPC restoring utilities within 24-48 hours."
        ],
        "next_steps": [
            "Lodge an immediate complaint with the local police station for illegal cutoff of essential utilities.",
            "Approach the Rent Authority / Civil Court for an interim mandatory injunction ordering immediate restoration of water/power.",
            "Document all communications, threats, and photos/videos of disconnected meters or altered door locks."
        ],
        "sources": [
            "Transfer of Property Act, 1882 (Section 106 & 111)",
            "State Specific Rent Control Acts (Prohibition of cutting essential services)",
            "Supreme Court: Bishan Das v. State of Punjab"
        ],
        "confidence": 99
    },
    {
        "id": "prop-03",
        "category": "Property Law",
        "keywords": ["rera", "builder delay", "flat possession delayed", "builder compensation", "delayed possession interest", "real estate fraud"],
        "question": "What legal rights do I have if a real estate builder delays handover of my apartment?",
        "answer": "Under Section 18 of RERA (Real Estate Regulation and Development Act, 2016), homebuyers have two statutory remedies: (1) withdraw from the project and claim 100% refund of all deposited amounts with interest at SBI highest MCLR + 2%, or (2) stay invested and demand monthly delay interest for every month of delay until actual possession with Occupancy Certificate.",
        "simple_explanation": "Builders can no longer hide behind force majeure excuses. If the agreed possession date in your agreement has passed, RERA guarantees you monthly financial compensation or complete exit with interest.",
        "important_points": [
            "Right to exit: Homebuyer can demand full refund of principal plus statutory interest without deduction of forfeiture charges.",
            "Right to delay interest: If you wish to retain the flat, the promoter must pay monthly interest until handover.",
            "Pioneer Urban Precedent: The Supreme Court ruled that one-sided developer agreements with punitive exit clauses are null and void.",
            "Dual forums: Complainants can approach State RERA Authority or Consumer Disputes Redressal Commission (NCDRC)."
        ],
        "next_steps": [
            "Collate the Allotment Letter, Builder-Buyer Agreement (BBA), and all bank payment receipts.",
            "Send a formal statutory notice to the promoter citing Section 18 of RERA 2016.",
            "File an online complaint before your State RERA Authority (Form M) seeking interest or refund."
        ],
        "sources": [
            "Real Estate (Regulation and Development) Act, 2016 (Section 18, 19 & 31)",
            "Supreme Court: Pioneer Urban Land & Infrastructure Ltd. v. Govindan Raghavan (2019)",
            "Supreme Court: Imperia Structures Ltd. v. Anil Patni (2020)"
        ],
        "confidence": 97
    },
    {
        "id": "prop-04",
        "category": "Property Law",
        "keywords": ["ancestral property", "partition", "daughters share", "coparcenary", "family property division", "vineeta sharma"],
        "question": "How can ancestral property be divided among legal heirs, and do daughters have an equal share?",
        "answer": "Under the landmark Supreme Court ruling in Vineeta Sharma v. Rakesh Sharma (2020) and Section 6 of the Hindu Succession Act, daughters are coparceners by birth with rights equal to sons in ancestral property. Ancestral property can be partitioned through a registered Partition Deed or by filing a Civil Partition Suit.",
        "simple_explanation": "Daughters and sons inherit identical rights in ancestral property. It does not matter whether the father was alive in 2005; the right exists from birth. Any family settlement excluding married or unmarried daughters without their registered consent is invalid.",
        "important_points": [
            "Four-generation lineage: Ancestral property must remain undivided across four generations of male/female coparceners.",
            "Self-acquired vs Ancestral: Property purchased by a person with their own earnings is self-acquired; the owner can will it to anyone.",
            "Registered deed required: An oral partition or unregistered family arrangement cannot defeat statutory coparcenary shares.",
            "Limitation period: A civil suit for partition can be filed within 12 years of being denied rightful possession."
        ],
        "next_steps": [
            "Obtain certified revenue records, Jamabandi, RoR (Record of Rights), and mutation copies from the Tehsil office.",
            "Issue a legal notice demanding partition by metes and bounds.",
            "If co-heirs refuse, file a Civil Suit for Partition and Separate Possession before the District Civil Judge."
        ],
        "sources": [
            "Hindu Succession Act, 1956 (Section 6 & 8)",
            "Supreme Court: Vineeta Sharma v. Rakesh Sharma (2020) 9 SCC 1",
            "Code of Civil Procedure, 1908 (Order 20 Rule 18 - Partition Decree)"
        ],
        "confidence": 98
    },
    {
        "id": "prop-05",
        "category": "Property Law",
        "keywords": ["senior citizen", "revoke gift deed", "maintenance welfare parents", "children abandon parents", "property gifted to son"],
        "question": "Can elderly parents revoke a property gift deed given to their children if the children fail to take care of them?",
        "answer": "Yes. Under Section 23 of the Maintenance and Welfare of Parents and Senior Citizens Act 2007, any transfer of property (gift deed or settlement) by a senior citizen on the condition that the transferee provides basic amenities and physical needs can be declared void by the Maintenance Tribunal if the transferee fails or refuses to provide such care.",
        "simple_explanation": "If parents gift their house or land to a son or daughter and the child later mistreats, abandons, or refuses to support them, the parents can petition the local Sub-Divisional Magistrate (SDM) Tribunal to cancel the gift deed and evict the child.",
        "important_points": [
            "Special fast-track tribunal: Handled by the SDM Maintenance Tribunal without cumbersome civil court procedures.",
            "Deemed fraud/coercion: Under Section 23, failure to provide food, shelter, and medical care is deemed an act of fraud.",
            "Eviction powers: The Tribunal and High Courts have repeatedly upheld the power to evict abusive children from senior citizens' residences.",
            "Elder Line: Call National Helpline 14567 for free counseling and administrative aid."
        ],
        "next_steps": [
            "Gather copy of the registered Gift Deed and evidence of neglect (medical bills, living condition photos).",
            "File an application under Section 23 before the local Sub-Divisional Magistrate (Maintenance Tribunal).",
            "Seek interim maintenance and an order declaring the transfer void and restoring possession."
        ],
        "sources": [
            "Maintenance and Welfare of Parents and Senior Citizens Act, 2007 (Section 23 & 24)",
            "Supreme Court: S. Vanitha v. Deputy Commissioner, Bengaluru (2020)",
            "Delhi High Court: Sunny Paul v. State of NCT of Delhi"
        ],
        "confidence": 96
    },

    # --- CONTRACT LAW ---
    {
        "id": "cont-01",
        "category": "Contract Law",
        "keywords": ["cheque bounce", "section 138", "insufficient funds", "dishonoured cheque", "legal notice cheque bounce", "bounced cheque timeline"],
        "question": "What is the mandatory statutory procedure and timeline if a cheque bounces in India?",
        "answer": "Under Section 138 of the Negotiable Instruments Act 1881, cheque bounce is a criminal offence punishable by up to 2 years imprisonment or a fine up to twice the cheque amount. Strict statutory timelines apply: present cheque within 3 months, issue legal notice within 30 days of receiving bank return memo, allow 15 days to pay, and file complaint within 30 days thereafter.",
        "simple_explanation": "Do not miss the deadlines. Once your bank gives you the bounce memo (e.g. 'Funds Insufficient'), you MUST send a registered legal demand notice within 30 calendar days giving the issuer 15 days to pay.",
        "important_points": [
            "Legally enforceable debt: Cheque must have been issued for discharge of a lawful debt, not as a gift or unlawful loan.",
            "30-day notice window: Mandatory statutory legal demand notice must be dispatched within 30 days of receiving the return memo.",
            "15-day grace period: The drawer has exactly 15 days from receiving notice to make payment.",
            "30-day filing window: If payment is unpaid on the 16th day, criminal complaint must be filed in Court within 30 days.",
            "Interim compensation: Under Section 143A, the Magistrate can order the accused to deposit up to 20% of the cheque amount during trial."
        ],
        "next_steps": [
            "Preserve original dishonoured cheque and the bank Return Memo slip.",
            "Instruct an advocate to send a Section 138 Statutory Legal Demand Notice by Registered Post AD / Speed Post.",
            "If unpaid after 15 days, file a Criminal Complaint under Section 138 before the Judicial Magistrate having jurisdiction over your bank branch."
        ],
        "sources": [
            "Negotiable Instruments Act, 1881 (Sections 138, 142 & 143A)",
            "Supreme Court: Dashrath Rupsingh Rathod v. State of Maharashtra",
            "Supreme Court: Bir Singh v. Mukesh Kumar (2019)"
        ],
        "confidence": 99
    },
    {
        "id": "cont-02",
        "category": "Contract Law",
        "keywords": ["non-compete", "post-employment non-compete", "employment agreement", "restrictive covenant", "section 27 contract act", "working for competitor"],
        "question": "Is a post-employment non-compete clause legally enforceable in India?",
        "answer": "No. Under Section 27 of the Indian Contract Act 1872, any agreement that restrains anyone from exercising a lawful profession, trade, or business of any kind is void to that extent. Post-termination non-compete clauses in employment contracts are completely unenforceable and void under Indian law.",
        "simple_explanation": "An employer cannot legally prevent you from joining a direct competitor or starting a similar business after you resign. The Supreme Court has firmly held that the freedom to work overrides post-job restrictive covenants.",
        "important_points": [
            "Section 27 absolute bar: Indian law does not follow the UK/US 'rule of reasonable restraint'; non-competes post-employment are void.",
            "During employment valid: Restricting an employee from doing side-business (moonlighting) during the tenure of active service is valid.",
            "Confidentiality & Trade Secrets: While non-competes are void, NDAs and theft of proprietary trade secrets or customer databases are actionable.",
            "Non-solicitation: Moderate non-solicitation covenants (not poaching coworkers for 1 year) are generally viewed more favorably by courts."
        ],
        "next_steps": [
            "Review your employment contract clauses alongside Section 27 of Indian Contract Act.",
            "Ensure you do not download, copy, or misappropriate any proprietary source code, internal spreadsheets, or customer lists.",
            "If threatened with legal action by ex-employer, reply through legal counsel citing Percept D'Mark v. Zaheer Khan."
        ],
        "sources": [
            "Indian Contract Act, 1872 (Section 27 - Agreement in restraint of trade, void)",
            "Supreme Court: Percept D'Mark (India) Pvt. Ltd. v. Zaheer Khan (2006) 4 SCC 227",
            "Supreme Court: Niranjan Shankar Golikari v. Century Spinning & Mfg Co. (1967)"
        ],
        "confidence": 99
    },
    {
        "id": "cont-03",
        "category": "Contract Law",
        "keywords": ["breach of contract", "damages", "liquidated damages", "specific performance", "vendor default", "section 73 contract act"],
        "question": "What legal remedies and financial damages can I claim if someone breaches a contract with me?",
        "answer": "Under Sections 73 and 74 of the Indian Contract Act 1872, the non-defaulting party can claim: (1) General compensatory damages for direct losses naturally arising in the usual course of things, (2) Liquidated damages or agreed penalties specified in the contract (subject to court reasonableness), and (3) Specific Performance of the contract under the Specific Relief Act 1963.",
        "simple_explanation": "If a vendor, contractor, or business partner defaults on their agreed contractual duties, you can sue them for financial reimbursement of the exact money you lost or seek court orders forcing them to complete performance.",
        "important_points": [
            "Direct vs Remote damages: Section 73 compensates direct and foreseeable losses, but not remote or indirect speculative damages.",
            "Duty to mitigate: The aggrieved party has a legal duty to take reasonable steps to minimize their financial loss after breach.",
            "Section 74 Liquidated Damages: Mentioning ₹10 Lakhs penalty does not guarantee ₹10 Lakhs; the court will award reasonable compensation up to that ceiling based on actual proof.",
            "Specific Relief Act (2018 Amendment): Specific performance is now a general rule rather than a discretionary remedy in commercial contracts."
        ],
        "next_steps": [
            "Issue a formal Notice of Default specifying the exact contractual clauses breached and giving cure period.",
            "Collate invoices, bank transactions, and records demonstrating actual financial injury.",
            "Invoke the contract's dispute resolution mechanism (Arbitration or Commercial Court under Commercial Courts Act 2015)."
        ],
        "sources": [
            "Indian Contract Act, 1872 (Sections 73, 74 & 75)",
            "Specific Relief Act, 1963 (as amended in 2018)",
            "Supreme Court: Kailash Nath Associates v. DDA (2015) 4 SCC 136"
        ],
        "confidence": 97
    },
    {
        "id": "cont-04",
        "category": "Contract Law",
        "keywords": ["electronic signature", "e-contract", "digital contract", "email agreement", "whatsapp agreement", "section 10A IT act"],
        "question": "Are contracts concluded over email, WhatsApp, or through electronic signatures legally binding in India?",
        "answer": "Yes. Under Section 10A of the Information Technology Act 2000, contracts formed through electronic communications and records are valid and enforceable. Electronic signatures complying with Section 3A of the IT Act (like Aadhaar eSign or Digital Signature Certificates - DSC) have the same legal standing as physical wet-ink signatures under the Indian Evidence Act.",
        "simple_explanation": "You do not need paper or a notary for most commercial contracts. A clear mutual agreement with offer, acceptance, and consideration exchanged over email or WhatsApp is fully recognized in court.",
        "important_points": [
            "Section 10A IT Act: Formulating contracts via email exchanges is completely lawful and recognized by courts.",
            "Aadhaar eSign validity: eSign provided by licensed Certifying Authorities (CDAC, NSDL) is legally equivalent to physical signatures.",
            "Stamp Duty: Electronic contracts must still be stamped as per relevant State Stamp Acts (online e-stamping available via Stock Holding Corporation - SHCIL).",
            "Exceptions: Wills, trusts, power of attorney, and real estate sale deeds cannot be executed electronically."
        ],
        "next_steps": [
            "Preserve unedited electronic email trails, timestamps, and WhatsApp chat exports.",
            "Procure an e-certificate under Section 63 BSA 2023 (formerly Section 65B Evidence Act) when submitting digital evidence in court.",
            "Ensure proper e-stamp duty payment to avoid admissibility objections in court."
        ],
        "sources": [
            "Information Technology Act, 2000 (Section 10A, 3A & First Schedule)",
            "Bharatiya Sakshya Adhiniyam, 2023 (Section 61 & 63 - Electronic Records)",
            "Supreme Court: Trimex International FZE v. Vedanta Aluminium Ltd. (2010)"
        ],
        "confidence": 98
    },

    # --- EMPLOYMENT LAW ---
    {
        "id": "emp-01",
        "category": "Employment & Labour Law",
        "keywords": ["unpaid salary", "employer not paying", "delayed salary", "salary recovery notice", "withholding salary", "wages act"],
        "question": "What legal action can an employee take if their company refuses to pay salary or delays wages?",
        "answer": "Withholding earned wages is illegal. Employees can: (1) Issue a formal Statutory Legal Demand Notice under the Payment of Wages Act 1936 giving 15 days to clear dues, (2) File a claim before the Labour Commissioner / Authority under Section 15 of Payment of Wages Act, (3) File a summary suit under Order 37 CPC in civil court, or (4) If unpaid debt exceeds threshold, petition NCLT under IBC as an Operational Creditor.",
        "simple_explanation": "An employer cannot withhold your salary for days worked, even if you are on notice period or company finances are tight. Earned salary is a statutory property right.",
        "important_points": [
            "Statutory right: Wages must be disbursed within 7 to 10 days of the end of the wage period.",
            "Full & Final Settlement (FnF): FnF dues and gratuity must typically be cleared within 30 to 45 days of an employee's last working day.",
            "Labour Commissioner complaints: Labor department conciliation officers can summon the managing director and attach company bank accounts.",
            "Director liability: Directors can be personally prosecuted under state Shops and Commercial Establishments Acts."
        ],
        "next_steps": [
            "Collect employment offer letter, payslips, resignation letter, approval email, and bank statements.",
            "Draft and serve a formal Statutory Demand Notice for Unpaid Wages giving 15 days.",
            "If unresolved, file an official grievance on the Shram Suvidha portal (shramsuvidha.gov.in) or local Labour Commissioner."
        ],
        "sources": [
            "Payment of Wages Act, 1936 (Sections 3, 5 & 15)",
            "Code on Wages, 2019",
            "State Shops and Commercial Establishments Acts"
        ],
        "confidence": 98
    },
    {
        "id": "emp-02",
        "category": "Employment & Labour Law",
        "keywords": ["relieving letter", "experience certificate", "employer refuses relieving letter", "withholding documents", "ex-employee documents"],
        "question": "Can an employer legally refuse to issue a relieving letter and experience certificate after resignation?",
        "answer": "No. Once an employee has served their contractual notice period or paid notice pay in lieu thereof, an employer has no legal right to withhold a Relieving Letter or Experience Certificate. Withholding service certificates impairs the employee's fundamental right to earn a livelihood under Article 21.",
        "simple_explanation": "A company cannot hold your career hostage. If you properly submitted resignation and handed over company assets, they are legally bound to issue your formal relieving and experience letters.",
        "important_points": [
            "Fundamental Right to Livelihood: High Courts have held that withholding relieving documents impairs constitutional rights to seek employment.",
            "Asset Handover: Ensure all laptops, ID badges, and corporate credentials have been signed off with an official handover acknowledgment.",
            "Notice Period Discrepancies: Even in cases of dispute over notice buyout, the employer must settle via monetary adjustment rather than withholding credentials.",
            "Damages for lost opportunities: If a new job offer is rescinded due to the ex-employer's willful withholding, the employee can sue for consequential damages."
        ],
        "next_steps": [
            "Send a written request with proof of asset handover and final date of employment.",
            "Serve a legal notice warning of damages for loss of subsequent employment opportunities.",
            "Lodge a complaint with the Labour Commissioner or file a civil suit for mandatory injunction."
        ],
        "sources": [
            "Constitution of India (Articles 19(1)(g) & 21)",
            "State Shops and Commercial Establishments Acts",
            "Bombay High Court: Pradeep S. Deshpande v. State of Maharashtra"
        ],
        "confidence": 97
    },
    {
        "id": "emp-03",
        "category": "Employment & Labour Law",
        "keywords": ["gratuity", "gratuity calculation", "5 years service", "gratuity eligibility", "gratuity ceiling", "payment of gratuity act"],
        "question": "When does an employee become eligible for statutory gratuity and how is it calculated?",
        "answer": "Under the Payment of Gratuity Act 1972, an employee becomes eligible for gratuity upon rendering at least 5 years of continuous service with the employer (or upon death/disablement without 5-year requirement). Gratuity is calculated using the formula: (15 * Last Drawn Basic + DA * Number of Completed Years) / 26. The statutory tax-free ceiling is ₹20 Lakhs.",
        "simple_explanation": "For every completed year of service beyond 5 years, the employer must pay you 15 days of salary based on a 26-day working month. If you worked 4 years and 6 months or more in your 5th year, it is rounded up to 5 full years.",
        "important_points": [
            "5-year rule: Minimum 5 years of continuous service required (4 years 240 days in 5th year is recognized as 5 years by Supreme Court).",
            "Mandatory timeline: Gratuity must be paid within 30 days of resignation/retirement; late payment attracts mandatory 10% annual interest.",
            "Formula: Gratuity = (15 * [Basic Salary + Dearness Allowance] * Tenure in Years) / 26.",
            "Forfeiture: Gratuity can only be forfeited for proven acts of violence, moral turpitude, or willful damage causing financial loss to employer."
        ],
        "next_steps": [
            "Calculate your exact gratuity dues using our built-in Gratuity Calculator.",
            "Submit Form I (Application for Gratuity) to your employer within 30 days of leaving.",
            "If employer refuses or delays, file Form N before the Controlling Authority under the Payment of Gratuity Act."
        ],
        "sources": [
            "Payment of Gratuity Act, 1972 (Sections 4, 7 & 8)",
            "Supreme Court: Netram Sahu v. State of Chhattisgarh (2018)",
            "Ministry of Labour & Employment Guidelines"
        ],
        "confidence": 99
    },
    {
        "id": "emp-04",
        "category": "Employment & Labour Law",
        "keywords": ["posh act", "sexual harassment workplace", "internal complaints committee", "posh complaint timeline", "icc inquiry", "workplace harassment"],
        "question": "What are the legal rights and inquiry procedures under the POSH Act for workplace sexual harassment?",
        "answer": "Under the Prevention of Sexual Harassment (POSH) Act 2013, every organization with 10 or more employees must constitute an Internal Complaints Committee (ICC) headed by a senior woman employee. Aggrieved women have the right to file a written complaint within 3 months, and the ICC must complete its inquiry strictly within 90 days.",
        "simple_explanation": "The POSH Act protects women from unwelcome physical, verbal, or non-verbal conduct of a sexual nature, inappropriate messaging, or quid pro quo harassment. The complaint process is confidential, and retaliation is strictly prohibited.",
        "important_points": [
            "ICC Composition: Presiding officer must be a senior woman employee, at least 50% women members, and one external member from an NGO.",
            "Filing timeline: Complaint must be filed within 3 months of the incident (extendable by 3 months with recorded reasons).",
            "Interim relief: Aggrieved woman can request transfer, leave up to 3 months, or restraining the respondent during inquiry.",
            "90-day timebound inquiry: Inquiry must finish in 90 days, report submitted within 10 days, and employer must act within 60 days."
        ],
        "next_steps": [
            "Submit a signed written complaint (or 6 copies) to any member of your organization's Internal Complaints Committee (ICC).",
            "Preserve all relevant digital evidence: WhatsApp chats, emails, screenshots, call logs, or witness names.",
            "If the employer has no ICC or suppresses the complaint, file directly with the District Local Complaints Committee (LCC) or Police under BNS Section 74-79."
        ],
        "sources": [
            "Sexual Harassment of Women at Workplace (Prevention, Prohibition & Redressal) Act, 2013",
            "Supreme Court: Aureliano Fernandes v. State of Goa (2023)",
            "Supreme Court: Vishaka v. State of Rajasthan (1997)"
        ],
        "confidence": 99
    },

    # --- CONSUMER PROTECTION LAW ---
    {
        "id": "cons-01",
        "category": "Consumer Protection Law",
        "keywords": ["defective product", "refund refused", "e-commerce refund", "amazon refund", "flipkart refund", "e-daakhil", "consumer complaint"],
        "question": "What legal remedy do I have if an online shopping platform or merchant refuses a refund for a defective product?",
        "answer": "Under the Consumer Protection Act 2019 and E-Commerce Rules 2020, consumers have a statutory right to replacement or full refund for defective goods, deficient services, or counterfeit products. Platforms cannot disclaim liability through 'no return' fine print. Complaints can be filed online directly from home via e-Daakhil (edaakhil.nic.in).",
        "simple_explanation": "E-commerce platforms are legally responsible for misleading product descriptions and defective goods sold on their platforms. You do not need to visit a court in person; you can register a complaint online via e-Daakhil without hiring a lawyer.",
        "important_points": [
            "Product Liability (Section 84-86): Manufacturer, service provider, and marketplace seller are strictly liable for product flaws and injuries.",
            "e-Daakhil Portal: Complainants can file online cases in the District Consumer Commission located where the consumer resides.",
            "No fee up to ₹5 Lakhs: There is zero court fee for consumer claims up to ₹5,00,000.",
            "Unfair contract terms: Clauses forcing customers to accept store credit or disclaiming refund obligations are declared unfair trade practices."
        ],
        "next_steps": [
            "Call the National Consumer Helpline at 1915 or register grievance on consumerhelpline.gov.in.",
            "Issue a formal Statutory Consumer Demand Notice giving the seller/platform 15 days to refund.",
            "If ignored, log into edaakhil.nic.in, upload your invoice, photos of defects, and file an official complaint in your home District Commission."
        ],
        "sources": [
            "Consumer Protection Act, 2019 (Sections 2(7), 35, 84 & 89)",
            "Consumer Protection (E-Commerce) Rules, 2020",
            "National Consumer Disputes Redressal Commission (NCDRC) Precedents"
        ],
        "confidence": 99
    },
    {
        "id": "cons-02",
        "category": "Consumer Protection Law",
        "keywords": ["dark patterns", "hidden charges", "forced subscription", "drip pricing", "deceptive web design", "ccpa guidelines"],
        "question": "What are dark patterns in e-commerce and what legal protection do consumers have against hidden fees and deceptive design?",
        "answer": "Under the Central Consumer Protection Authority (CCPA) Guidelines for Prevention and Regulation of Dark Patterns 2023, misleading UI/UX tricks designed to manipulate consumer choice—such as false urgency, basket sneaking, drip pricing, forced action, and subscription traps—are strictly illegal unfair trade practices punishable by fines up to ₹50 Lakhs.",
        "simple_explanation": "If a website sneaks unexpected travel insurance into your shopping cart, displays fake countdown timers ('Only 1 room left!'), or hides the total price until the final payment page, they are committing illegal dark patterns.",
        "important_points": [
            "13 Prohibited Dark Patterns: False urgency, basket sneaking, confirm shaming, forced action, subscription trap, drip pricing, etc.",
            "Drip pricing: Incrementally adding mandatory convenience fees or cleaning fees at checkout is strictly prohibited.",
            "Forced consent: Pre-ticked checkboxes for optional insurance or magazine subscriptions are illegal.",
            "CCPA Penalties: The CCPA can issue recall orders, mandate unconditional refunds, and impose heavy monetary penalties on companies."
        ],
        "next_steps": [
            "Take screenshots/screen recordings of the deceptive checkout screen and pricing breakdown.",
            "Report the platform directly to the CCPA via email (cp-ccpa@nic.in) or call 1915.",
            "Demand a refund of any unauthorized charges added via pre-checked boxes or drip pricing."
        ],
        "sources": [
            "Guidelines for Prevention and Regulation of Dark Patterns, 2023 (CCPA)",
            "Consumer Protection Act, 2019 (Section 10 & 18)",
            "Ministry of Consumer Affairs, Food & Public Distribution Notifications"
        ],
        "confidence": 97
    },
    {
        "id": "cons-03",
        "category": "Consumer Protection Law",
        "keywords": ["flight cancellation", "airline refund", "denied boarding", "dgca car", "flight delay compensation", "lost baggage claim"],
        "question": "What compensation is an airline legally required to pay for cancelled flights, long delays, or lost luggage?",
        "answer": "Under the Directorate General of Civil Aviation (DGCA) Civil Aviation Requirements (CAR Section 3 Series M Part IV), if a flight is cancelled with less than 24 hours notice or delayed over 6 hours, the airline must provide free meals, alternate flights, or a 100% full refund plus statutory compensation between ₹5,000 to ₹10,000. For lost baggage, compensation up to ₹20,000 applies.",
        "simple_explanation": "Airlines cannot unilaterally cancel flights or strand passengers without accountability. DGCA regulations mandate instant alternate travel or full cash refunds (not airline vouchers) plus fixed compensation.",
        "important_points": [
            "Flight cancellation: If cancelled without 2-week notice, airline must offer alternate flight or refund + up to ₹10,000 compensation depending on block time.",
            "Denied boarding: If overbooked and boarding is denied involuntarily, passenger is entitled to 200% to 400% of one-way basic fare + fuel charge.",
            "No voucher coercion: Passengers have the statutory right to demand full cash refund directly to their source payment account.",
            "AirSewa portal: Grievances can be submitted directly on the Ministry of Civil Aviation AirSewa portal."
        ],
        "next_steps": [
            "Demand written cancellation/delay endorsement from airline ground staff at the airport counter.",
            "Submit a formal claim for refund and statutory DGCA compensation through the airline's nodal grievance officer.",
            "If unsatisfied within 30 days, file on airsewa.gov.in and file a consumer complaint on e-Daakhil for deficiency of service."
        ],
        "sources": [
            "DGCA Civil Aviation Requirements (CAR Section 3, Series M, Part IV)",
            "Consumer Protection Act, 2019 (Deficiency in Service)",
            "NCDRC: Indigo Airlines & Air India Precedents on Passenger Rights"
        ],
        "confidence": 97
    },

    # --- FAMILY LAW ---
    {
        "id": "fam-01",
        "category": "Family & Matrimonial Law",
        "keywords": ["mutual divorce", "divorce procedure", "cooling off period", "section 13b", "mutual consent divorce timeline", "amardeep singh"],
        "question": "What is the procedure for mutual consent divorce in India and can the 6-month cooling-off period be waived?",
        "answer": "Under Section 13B of the Hindu Marriage Act 1955 (and Section 28 of Special Marriage Act), mutual consent divorce requires: (1) parties living separately for at least 1 year, (2) filing a joint petition (First Motion), (3) a statutory 6-month cooling-off period, and (4) Second Motion. Under the Supreme Court's Amardeep Singh ruling, the 6-month period can be waived upon application if disputes are resolved.",
        "simple_explanation": "Mutual divorce is the quickest and least contentious route to dissolve a marriage. If both spouses have agreed on alimony, property division, and child custody, the entire process can be concluded in as little as 2 to 4 weeks with a waiver application.",
        "important_points": [
            "1-year separation: Spouses must have lived separately for at least one year prior to filing the petition.",
            "Settlement Agreement: All financial terms, permanent alimony, return of Stridhan, and child custody must be documented in a written MoU.",
            "Waiver of 6 months: As per Amardeep Singh v. Harveen Kaur (2017), family courts can waive the cooling-off period after 1 week of First Motion.",
            "Virtual hearings: Many High Courts now permit virtual video conferencing appearances if one spouse resides abroad."
        ],
        "next_steps": [
            "Draft a comprehensive Memorandum of Understanding (MoU) detailing alimony, property settlement, and custody.",
            "File Joint Petition under Section 13B(1) before the Family Court having territorial jurisdiction.",
            "Simultaneously file an application for waiver of the Section 13B(2) cooling-off period."
        ],
        "sources": [
            "Hindu Marriage Act, 1955 (Section 13B)",
            "Special Marriage Act, 1954 (Section 28)",
            "Supreme Court: Amardeep Singh v. Harveen Kaur (2017) 8 SCC 746"
        ],
        "confidence": 99
    },
    {
        "id": "fam-02",
        "category": "Family & Matrimonial Law",
        "keywords": ["maintenance", "alimony", "section 125", "wife maintenance", "child maintenance", "rajnesh v neha", "interim maintenance"],
        "question": "How is maintenance and alimony determined in family courts per Supreme Court guidelines?",
        "answer": "Under Section 125 of CrPC / Section 144 BNSS and Section 24/25 of the Hindu Marriage Act, maintenance is determined based on the landmark Supreme Court ruling in Rajnesh v. Neha (2020). Both spouses must file mandatory detailed Affidavits of Assets and Liabilities. Courts evaluate standard of living, spouse's actual earning capacity, dependent children, and typically award 20% to 25% of the husband's net monthly income.",
        "simple_explanation": "A husband cannot evade maintenance by artificially showing zero income or resigning from his job. The Supreme Court mandates sworn disclosure of all bank accounts, ITR filings, credit card bills, and properties to ensure fair maintenance.",
        "important_points": [
            "Affidavit of Assets & Liabilities: Both parties must disclose bank statements, investments, salary slips, and lifestyle expenses under oath.",
            "Interim maintenance: Ordered quickly to ensure the dependent spouse and minor children can survive during trial.",
            "Educated wife capable of earning: Courts consider educational qualifications, but mere earning potential does not bar maintenance if she has been out of the workforce.",
            "Benchmarking standard: Wife is entitled to enjoy the same lifestyle and comfort as she did in the matrimonial home."
        ],
        "next_steps": [
            "Collate proof of spouse's income: ITR acknowledgments, salary slips, LinkedIn profile, vehicle registrations, and lifestyle photos.",
            "File petition under Section 125 BNSS (CrPC) or Section 24 HMA along with the standard format Affidavit of Assets.",
            "Request execution orders or attachment of salary if the spouse defaults on court-ordered maintenance."
        ],
        "sources": [
            "Bharatiya Nagarik Suraksha Sanhita, 2023 (Section 144 / CrPC 125)",
            "Hindu Marriage Act, 1955 (Sections 24 & 25)",
            "Supreme Court: Rajnesh v. Neha (2021) 2 SCC 324"
        ],
        "confidence": 98
    },
    {
        "id": "fam-03",
        "category": "Family & Matrimonial Law",
        "keywords": ["domestic violence", "dv act", "protection order", "residence order", "husband violence", "in laws torture"],
        "question": "How can a victim of domestic abuse seek immediate legal protection and residence rights?",
        "answer": "Under the Protection of Women from Domestic Violence Act (PWDVA) 2005, an aggrieved woman can immediately file an application before the Judicial Magistrate seeking: (1) Protection Orders (restraining abuser from entering her workplace or residence), (2) Residence Orders (prohibiting her eviction from the shared household), (3) Monetary relief, and (4) Temporary custody of children. Police and Protection Officers must assist within 24 hours.",
        "simple_explanation": "The DV Act is a fast-track civil remedy designed for urgent relief. A woman cannot be thrown out of her matrimonial home or denied shelter, even if the house is in her father-in-law's name.",
        "important_points": [
            "Shared Household: Supreme Court in Satish Chander Ahuja held that a wife has the right to reside in the shared household even if it belongs to in-laws.",
            "Types of abuse covered: Physical, emotional, verbal, sexual, and economic abuse (denying financial support or seizing Stridhan).",
            "Emergency Protection Orders: Section 18 orders can be issued on the very first day of hearing to restrain the respondent.",
            "Stridhan recovery: Husband and in-laws must return all wedding jewelry, gifts, and Stridhan items to the woman."
        ],
        "next_steps": [
            "Call the Women Helpline 181 or 1091, or National Emergency 112 for immediate physical safety.",
            "Contact the local Protection Officer (appointed in every district) to prepare a Domestic Incident Report (DIR).",
            "File an application under Section 12 of PWDVA before the Magistrate for protection and residence orders."
        ],
        "sources": [
            "Protection of Women from Domestic Violence Act, 2005 (Sections 12, 18, 19, 20 & 22)",
            "Supreme Court: Satish Chander Ahuja v. Sneha Ahuja (2020) 10 SCC 788",
            "Supreme Court: Prabha Tyagi v. Kamlesh Devi (2022)"
        ],
        "confidence": 99
    },

    # --- CYBER LAW & DIGITAL FRAUD ---
    {
        "id": "cyb-01",
        "category": "Cyber Law & Digital Fraud",
        "keywords": ["upi fraud", "money stolen online", "bank scam", "helpline 1930", "golden hour cyber", "cybercrime portal", "unauthorized transaction"],
        "question": "What is the emergency legal procedure to recover stolen money after a fraudulent UPI or banking transaction?",
        "answer": "Immediately call the National Cyber Crime Helpline at 1930 within the 'Golden Hour' (first 2-4 hours). The 1930 system is integrated directly with the Indian Financial Cyber Fraud Reporting and Management System (CFCFRMS), which triggers an automated freeze request to the recipient bank and wallet accounts before scammers can withdraw the cash. Simultaneously register on cybercrime.gov.in and notify your bank within 3 days for RBI Zero Liability.",
        "simple_explanation": "Speed is everything. If you call 1930 immediately, police can freeze the scammer's bank account before the money is moved to crypto or ATMs. If reported to your bank within 3 days, RBI guidelines make the bank refund unauthorized debits.",
        "important_points": [
            "Helpline 1930: Call immediately with transaction UTR numbers, debit timestamps, and bank account details.",
            "Automated Inter-Bank Freeze: 1930 communicates directly with 250+ banks, gateways, and wallets to place lien on fraudulent funds.",
            "RBI Zero Liability Circular: If you report an unauthorized electronic transaction within 3 working days, zero liability applies to the customer.",
            "Golden Hour window: Scammers transfer stolen funds across 4 to 6 mule accounts within hours; speed is vital."
        ],
        "next_steps": [
            "Call 1930 immediately and provide your bank account, suspect's account/VPA, and transaction UTR number.",
            "Block your debit/credit card and internet banking via your bank's mobile banking app or helpline.",
            "File a formal written dispute with your home bank within 72 hours claiming RBI Zero Liability protection.",
            "Complete registration of the FIR on cybercrime.gov.in and obtain an acknowledgement number."
        ],
        "sources": [
            "RBI Master Direction: Customer Protection - Limiting Liability of Customers in Unauthorized Electronic Banking Transactions (2017)",
            "Information Technology Act, 2000 (Sections 43, 66C & 66D)",
            "Ministry of Home Affairs - Indian Cyber Crime Coordination Centre (I4C)"
        ],
        "confidence": 99
    },
    {
        "id": "cyb-02",
        "category": "Cyber Law & Digital Fraud",
        "keywords": ["deepfake", "blackmail", "morphing photo", "cyberstalking", "online harassment", "non consensual imagery", "sextortion"],
        "question": "What legal action can I take if someone creates a deepfake, blackmails me, or leaks morphed photos online?",
        "answer": "Under Sections 66E (violation of privacy) and 67/67A of the IT Act, along with Sections 77-79 and 356 of Bharatiya Nyaya Sanhita (BNS 2023), generating non-consensual deepfakes, morphing intimate photos, online stalking, and extortion are non-bailable criminal offences punishable by up to 5-7 years imprisonment. Platforms are legally mandated to remove non-consensual sexually explicit content within 24 hours of reporting.",
        "simple_explanation": "Do not pay extortion money or delete evidence. Indian cyber laws strictly penalize deepfakes and morphing. Social media platforms are legally required under the IT Rules 2021 to take down such content within 24 hours.",
        "important_points": [
            "24-Hour Takedown Rule: Under Rule 3(2)(b) of the IT Rules 2021, social media platforms must remove morphed or non-consensual intimate imagery within 24 hours.",
            "StopNCII.org integration: Indian cyber police partner with StopNCII.org to generate hash values that prevent the image from ever being uploaded to major platforms.",
            "Never pay blackmailers: Blackmailers demand more money once paid; preserve chats and approach cyber police immediately.",
            "Zero FIR: Complaints can be registered online or at any police station across India."
        ],
        "next_steps": [
            "Take screenshots of extortion chats, profile URLs, phone numbers, and payment QR codes.",
            "Do NOT engage or transfer any money to the blackmailer.",
            "Lodge an urgent complaint on cybercrime.gov.in under 'Report Crime Related to Women / Child'.",
            "Submit takedown notices to platform grievance officers citing Rule 3(2)(b) of IT Rules 2021."
        ],
        "sources": [
            "Information Technology Act, 2000 (Sections 66E, 67, 67A & 67B)",
            "Information Technology (Intermediary Guidelines & Digital Media Ethics Code) Rules, 2021",
            "Bharatiya Nyaya Sanhita, 2023 (Sections 77 - Stalking, 78 - Voyeurism & 308 - Extortion)"
        ],
        "confidence": 99
    },
    {
        "id": "cyb-03",
        "category": "Cyber Law & Digital Fraud",
        "keywords": ["dpdp act", "data privacy", "data breach", "personal data protection", "right to erasure", "data fiduciary"],
        "question": "What rights do citizens have over their personal data under the Digital Personal Data Protection (DPDP) Act 2023?",
        "answer": "Under the DPDP Act 2023, Indian citizens (Data Principals) have enforceable statutory rights: (1) Right to access an itemized summary of personal data held by companies, (2) Right to correction and erasure (right to be forgotten) once the purpose is served, (3) Right to grievance redressal, and (4) Right to nominate an heir. Companies (Data Fiduciaries) face penalties up to ₹250 Crores for data breaches.",
        "simple_explanation": "Companies can no longer spam you, harvest your contacts without explicit consent, or retain your personal data indefinitely. You have the legal right to order any app or business to permanently delete your personal data.",
        "important_points": [
            "Unconditional consent: Consent must be free, specific, informed, and capable of being withdrawn as easily as it was given.",
            "Purpose limitation: Companies cannot use your phone number collected for billing to send unsolicited marketing SMS.",
            "Data Protection Board of India (DPBI): Adjudicatory body with powers to inspect companies and levy penalties up to ₹250 Crores.",
            "Breach notification: Companies must notify both the Data Protection Board and impacted users immediately upon discovering a data breach."
        ],
        "next_steps": [
            "Submit a formal Data Erasure / Correction request to the company's designated Data Protection Officer (DPO).",
            "If the company fails to respond within 30 days or rejects your request, escalate to the Data Protection Board of India.",
            "File a complaint with CCPA for unauthorized telemarketing spam under the Consumer Protection Act."
        ],
        "sources": [
            "Digital Personal Data Protection Act, 2023 (Sections 6, 11, 12, 13 & 33)",
            "Supreme Court: Justice K.S. Puttaswamy (Retd.) v. Union of India (2017)",
            "TRAI Telecom Commercial Communications Customer Preference Regulations (TCCCPR)"
        ],
        "confidence": 97
    },

    # --- CRIMINAL LAW (BNS / BNSS / BSA 2023) ---
    {
        "id": "crim-01",
        "category": "Criminal Law & Police Procedures",
        "keywords": ["zero fir", "police refuse fir", "fir registration", "cognizable crime", "section 173 bnss", "lalita kumari"],
        "question": "What is a Zero FIR and what can I do if a police station refuses to register an FIR?",
        "answer": "A Zero FIR can be registered at ANY police station irrespective of where the crime took place, without jurisdiction constraints; it is assigned a number '0' and transferred to the jurisdictional police station for investigation. Under Section 173 BNSS 2023 and the Supreme Court's Lalita Kumari judgment, police are legally obligated to register an FIR for all cognizable offenses.",
        "simple_explanation": "A police officer cannot say 'this happened outside our area, go to another station'. They must register a Zero FIR immediately. If an officer refuses, you can send the complaint in writing to the Superintendent of Police (SP) or approach a Magistrate.",
        "important_points": [
            "Zero FIR legal obligation: Ensures immediate preservation of evidence and medical examination for victims of crimes.",
            "Mandatory under Lalita Kumari: Police have zero discretion to refuse registration of a cognizable offence.",
            "Remedy 1: Submit a written complaint by registered post to the Superintendent of Police (SP) under Section 173(4) BNSS.",
            "Remedy 2: File a private application before the Judicial Magistrate under Section 175(3) BNSS directing police to register FIR.",
            "Punishment for police: Officers willfully refusing to register an FIR face criminal prosecution under Section 199 BNS."
        ],
        "next_steps": [
            "Draft a factual, chronological signed complaint detailing the crime, suspect details, and witnesses.",
            "Demand a Zero FIR and obtain a signed copy of the FIR acknowledgment (free of charge as per law).",
            "If refused, dispatch the complaint to the district SP / Commissioner of Police via Registered Post AD and retain the postal tracking receipt."
        ],
        "sources": [
            "Bharatiya Nagarik Suraksha Sanhita, 2023 (Section 173 - Information in cognizable cases)",
            "Supreme Court: Lalita Kumari v. Govt. of U.P. (2014) 2 SCC 1",
            "Ministry of Home Affairs Advisory on Zero FIR"
        ],
        "confidence": 99
    },
    {
        "id": "crim-02",
        "category": "Criminal Law & Police Procedures",
        "keywords": ["arrest rights", "police arrest safeguards", "dk basu guidelines", "section 35 bnss", "handcuffing", "illegal detention"],
        "question": "What are my constitutional and statutory rights if police attempt to arrest or detain me?",
        "answer": "Under Article 22 of the Constitution, Section 35-47 of BNSS 2023, and the D.K. Basu guidelines, every citizen has mandatory rights: (1) Right to know grounds of arrest, (2) Right to see arresting officer's name badge, (3) Preparation of an Arrest Memo signed by a witness, (4) Right to inform a friend/relative within 8-12 hours, (5) Medical examination every 48 hours, (6) Production before a Magistrate within 24 hours, and (7) Right to legal counsel.",
        "simple_explanation": "Police cannot arrest you secretly or arbitrarily. For offenses with punishment up to 7 years, they cannot arrest you directly without first serving an Appearance Notice (Section 35 BNSS). You must be presented before a Judge within 24 hours.",
        "important_points": [
            "Notice of Appearance (Section 35 BNSS): For crimes punishable up to 7 years, arrest is prohibited unless written necessity grounds exist; an appearance notice is mandatory.",
            "Arrest Memo: A formal written document stating time, date, place, and signed by at least one independent witness or family member.",
            "24-Hour Constitutional Deadline: Police cannot detain anyone beyond 24 hours without an express judicial remand order from a Magistrate.",
            "Women arrest safeguards: A woman cannot be arrested after sunset and before sunrise, and must be arrested only by a female police officer.",
            "Handcuffing restrictions: Routine handcuffing is unconstitutional unless the accused is violent or a proven flight risk."
        ],
        "next_steps": [
            "Ask the officer politely: 'Under what section and offence am I being detained or summoned?'",
            "Demand that your family member or advocate be notified immediately as per Section 36 BNSS.",
            "Insist on an entry in the Station General Diary (GD) and medical checkup before detention."
        ],
        "sources": [
            "Constitution of India (Article 21 & 22)",
            "Bharatiya Nagarik Suraksha Sanhita, 2023 (Sections 35, 36, 43, 47 & 58)",
            "Supreme Court: D.K. Basu v. State of West Bengal (1997) 1 SCC 416",
            "Supreme Court: Arnesh Kumar v. State of Bihar (2014) 8 SCC 273"
        ],
        "confidence": 99
    },
    {
        "id": "crim-03",
        "category": "Criminal Law & Police Procedures",
        "keywords": ["anticipatory bail", "pre arrest bail", "section 482 bnss", "false criminal case", "arrest threat", "bail procedure"],
        "question": "How can someone apply for anticipatory bail to prevent wrongful arrest in a false criminal case?",
        "answer": "Under Section 482 of BNSS 2023 (formerly Section 438 CrPC), any person who has a reasonable apprehension of arrest in a non-bailable offence can petition the Sessions Court or High Court for Anticipatory Bail. If granted, police cannot take the person into custody upon arrest; they must immediately release the individual on personal bond.",
        "simple_explanation": "If someone threatens to file a false FIR against you or you learn an FIR has been lodged, an advocate can file for Anticipatory Bail before the Sessions Judge. If approved, you cannot be jailed.",
        "important_points": [
            "Reasonable apprehension: You do not need to wait for an FIR to be registered; credible threats or preliminary inquiry notice are sufficient.",
            "Factors considered: Nature and gravity of accusation, applicant's prior criminal history, likelihood of fleeing justice or tampering with witnesses.",
            "Interim Protection: Courts frequently grant immediate interim anticipatory bail on the first day of hearing while issuing notice to the state.",
            "Conditions imposed: Accused must surrender passport, not leave the country without court permission, and join police interrogation whenever summoned."
        ],
        "next_steps": [
            "Collect copies of the FIR, written complaint, or notice summoning you to the police station.",
            "File an Anticipatory Bail petition under Section 482 BNSS before the Principal District & Sessions Judge.",
            "Prepare a clean affidavit disclosing all facts, proving your innocence and roots in society."
        ],
        "sources": [
            "Bharatiya Nagarik Suraksha Sanhita, 2023 (Section 482 - Direction for grant of bail)",
            "Supreme Court: Sushila Aggarwal v. State (NCT of Delhi) (2020) 5 SCC 1",
            "Supreme Court: Satender Kumar Antil v. CBI (2022) 10 SCC 51"
        ],
        "confidence": 98
    },
    {
        "id": "crim-04",
        "category": "Criminal Law & Police Procedures",
        "keywords": ["quash fir", "section 528 bnss", "section 482 crpc", "false fir", "malicious prosecution", "quashing criminal proceeding"],
        "question": "When can an innocent person petition the High Court to quash a false or malicious FIR?",
        "answer": "Under Section 528 of BNSS 2023 (formerly Section 482 CrPC), High Courts possess inherent powers to prevent abuse of the process of any court and to secure the ends of justice. An FIR and entire criminal proceedings can be quashed if: (1) the allegations, even if accepted at face value, disclose no cognizable offense, (2) the dispute is purely civil in nature disguised as criminal, or (3) the case is motivated by personal vendetta.",
        "simple_explanation": "If an ex-partner, business rival, or landlord files an absurd false criminal complaint to harass you or force a financial settlement, you can ask the High Court to throw out the FIR permanently.",
        "important_points": [
            "Bhajan Lal Landmark Guidelines: Supreme Court established 7 categories where criminal proceedings must be quashed.",
            "Civil disputes turned criminal: Using criminal complaints to settle commercial contracts, tenancy disputes, or debt collection is grounds for quashing.",
            "Stay on arrest: While the quashing petition is pending, High Courts routinely grant interim protection staying arrest or police investigation.",
            "Matrimonial compromise: False Section 498A / 85 BNS cases can be quashed by the High Court once spouses reach a mutual settlement."
        ],
        "next_steps": [
            "Obtain certified copies of the FIR, police complaint, and all supporting contracts demonstrating the civil nature of the transaction.",
            "File a Criminal Miscellaneous Petition under Section 528 BNSS before the jurisdictional High Court.",
            "Request an interim order staying coercive action by police pending final adjudication."
        ],
        "sources": [
            "Bharatiya Nagarik Suraksha Sanhita, 2023 (Section 528 - Inherent powers of High Court)",
            "Supreme Court: State of Haryana v. Bhajan Lal (1992) Supp (1) SCC 335",
            "Supreme Court: Anand Kumar Mohatta v. State (NCT of Delhi) (2019)"
        ],
        "confidence": 98
    },

    # --- CORPORATE, STARTUP & BUSINESS LAW ---
    {
        "id": "corp-01",
        "category": "Corporate, Startup & Business Law",
        "keywords": ["msme payment", "msme samadhaan", "delayed payment 45 days", "buyer not paying", "compound interest msme", "msmed act"],
        "question": "What legal remedy do small businesses have for delayed payments under the MSMED Act (MSME Samadhaan)?",
        "answer": "Under Section 15 and 16 of the MSMED Act 2006, buyers must make payment to MSME registered suppliers within the agreed period, not exceeding 45 days from the date of acceptance. If delayed, the buyer is legally liable to pay compound interest with monthly rests at 3 times the RBI Bank Rate. Suppliers can file claims on the MSME Samadhaan portal without paying court fees.",
        "simple_explanation": "If you are a registered MSME (Udyam Registration), big corporates cannot delay your invoices. The law guarantees compound interest at nearly 20% per year if payments exceed 45 days, and disputes are resolved by fast-track conciliation councils.",
        "important_points": [
            "Mandatory 45-day ceiling: Agreements cannot extend payment terms beyond 45 calendar days from delivery.",
            "Punitive compound interest: Section 16 mandates monthly compound interest at 3 times the prevailing RBI rate.",
            "Income Tax deduction bar (Section 43B(h)): Buyers cannot claim tax deductions on unpaid MSME expenses until actually paid.",
            "MSME Samadhaan: Entire dispute filing and tracking is completed online at samadhaan.msme.gov.in."
        ],
        "next_steps": [
            "Ensure your Udyam Registration was active on or before the invoice date.",
            "Send a formal statutory demand notice citing Section 15/16 of the MSMED Act.",
            "Log onto samadhaan.msme.gov.in, upload invoices, purchase orders, delivery challans, and file a delayed payment petition."
        ],
        "sources": [
            "Micro, Small and Medium Enterprises Development (MSMED) Act, 2006 (Sections 15, 16, 17 & 18)",
            "Finance Act 2023 (Section 43B(h) of the Income Tax Act)",
            "Supreme Court: Silpi Industries v. Kerala State Road Transport Corp (2021)"
        ],
        "confidence": 99
    },
    {
        "id": "corp-02",
        "category": "Corporate, Startup & Business Law",
        "keywords": ["founders agreement", "co-founder dispute", "equity vesting", "cliff period", "startup equity", "shareholders agreement"],
        "question": "What are the essential legal clauses in a Startup Founders Agreement and Equity Vesting schedule?",
        "answer": "A Founders Agreement must define: (1) Equity split and capital contributions, (2) Reverse vesting schedule (typically 4-year vesting with a 1-year cliff), (3) IP Assignment (ensuring all patents, code, and trademarks belong to the company, not individual founders), (4) Roles, responsibilities, and decision-making thresholds, (5) Non-compete and confidentiality during tenure, and (6) Bad Leaver / Good Leaver buyout provisions.",
        "simple_explanation": "Never start a business without an executed Founders Agreement. If a co-founder quits after 6 months, an equity vesting clause ensures they cannot walk away owning 50% of your company's equity.",
        "important_points": [
            "1-Year Cliff & 4-Year Vesting: Founder earns 25% of their equity after 12 months, and the remainder vests monthly over 36 months.",
            "IP Assignment: Code, designs, and domain names created prior to incorporation must be formally assigned to the corporate entity.",
            "Good Leaver vs Bad Leaver: If a founder is terminated for fraud or resigns prematurely, unvested shares are clawed back at nominal face value.",
            "Deadlock resolution: Mechanisms like shotgun clauses, independent mediation, or chairman casting vote to prevent operational paralysis."
        ],
        "next_steps": [
            "Draft a comprehensive Founders Agreement before issuing shares or seeking angel investment.",
            "Execute formal IP Assignment Agreements transferring all software repositories and trademarks to the company.",
            "Incorporate a Private Limited company (or LLP) to establish limited personal liability."
        ],
        "sources": [
            "Companies Act, 2013 (Sections 56, 62 & 179)",
            "Indian Contract Act, 1872",
            "DPIIT Startup India Legal Guidelines"
        ],
        "confidence": 98
    },

    # --- INTELLECTUAL PROPERTY RIGHTS (IPR) ---
    {
        "id": "ipr-01",
        "category": "Intellectual Property Rights (IPR)",
        "keywords": ["trademark registration", "brand protection", "trademark infringement", "passing off", "logo copyright", "class 9 35 42"],
        "question": "How do I protect my brand name and logo through trademark registration, and what is the difference between infringement and passing off?",
        "answer": "Under the Trade Marks Act 1999, registered trademarks grant exclusive rights to use the mark across chosen Nice Classification classes for 10 years (renewable indefinitely). Trademark Infringement applies to registered marks when a rival uses an identical or deceptively similar mark in the same class. Passing Off is a common-law tort protecting unregistered marks based on prior commercial use, market goodwill, and consumer confusion.",
        "simple_explanation": "Registering a trademark gives you nationwide monopoly over your brand name and logo. If someone copies your brand, you can sue them for an injunction, seize counterfeit goods, and claim damages.",
        "important_points": [
            "Symbol usage: Use 'TM' while the application is pending; use '®' ONLY after the Trademark Registry issues the official Registration Certificate.",
            "Prior User Rights: Under Indian law, a prior continuous user of a mark has superior rights even over a later registered proprietor.",
            "Remedies: Courts can grant ex-parte ad-interim injunctions, Anton Piller orders (search and seizure of counterfeit stock), and punitive damages.",
            "Distinctiveness: Descriptive or generic names (e.g. 'Best Coffee') cannot be registered; coined or arbitrary names (e.g. 'Kodak', 'Swiggy') enjoy the strongest legal protection."
        ],
        "next_steps": [
            "Conduct a comprehensive trademark availability search on ipindiaonline.gov.in.",
            "File online application (Form TM-A) with the Controller General of Patents, Designs and Trade Marks.",
            "If an opponent copies your mark, serve a Cease and Desist Legal Notice giving 7 days to remove the infringing branding."
        ],
        "sources": [
            "Trade Marks Act, 1999 (Sections 9, 11, 27, 28, 29 & 135)",
            "Trade Marks Rules, 2017",
            "Supreme Court: Cadila Health Care Ltd. v. Cadila Pharmaceuticals Ltd. (2001) 5 SCC 73"
        ],
        "confidence": 98
    },
    {
        "id": "ipr-02",
        "category": "Intellectual Property Rights (IPR)",
        "keywords": ["copyright", "software copyright", "fair dealing", "youtube copyright strike", "piracy", "copyright infringement"],
        "question": "How does copyright protection work in India and what constitutes fair dealing for educational or parody use?",
        "answer": "Under the Copyright Act 1957, copyright protection arises automatically upon creation of an original literary, dramatic, musical, artistic, or software work—registration is not mandatory but serves as prima facie evidence in court. Protection lasts for the author's lifetime plus 60 years. Section 52 provides statutory 'Fair Dealing' exemptions for private study, research, criticism, review, and reporting of current events.",
        "simple_explanation": "Your code, written articles, artwork, and videos are protected the moment you create them. Others cannot copy, distribute, or monetize your work without a license, except for fair use quotes in news, reviews, or educational commentary.",
        "important_points": [
            "Idea-Expression Dichotomy: Ideas, mathematical concepts, and algorithms cannot be copyrighted; only the specific expression or source code is protected.",
            "Software Protection: Computer software source code and object code are protected as 'literary works' under Section 2(o).",
            "Fair Dealing (Section 52): Non-commercial educational use, academic excerpts, and satire/parody are protected against infringement claims.",
            "Criminal Penalties: Willful copyright piracy is punishable under Section 63 with imprisonment from 6 months to 3 years and fines up to ₹2 Lakhs."
        ],
        "next_steps": [
            "Apply for voluntary registration on copyright.gov.in to obtain a Diary Number and Certificate.",
            "Include formal copyright notices (e.g. '© 2026 Author Name. All Rights Reserved') on your website and source code headers.",
            "Issue a DMCA / Statutory Takedown Notice to hosting platforms if your work is copied without authorization."
        ],
        "sources": [
            "Copyright Act, 1957 (Sections 13, 14, 51, 52 & 63)",
            "Supreme Court: R.G. Anand v. Delux Films (1978) 4 SCC 118",
            "Delhi High Court: Chancellor, Masters & Scholars of University of Oxford v. Rameshwari Photocopy Services"
        ],
        "confidence": 97
    },

    # --- CONSTITUTIONAL, RTI & CIVIL RIGHTS ---
    {
        "id": "const-01",
        "category": "Constitutional & Civil Rights",
        "keywords": ["rti", "right to information", "file rti", "public information officer", "government records", "rti timeline", "first appeal"],
        "question": "How do I file a Right to Information (RTI) application and what are the timelines?",
        "answer": "Under the RTI Act 2005, every Indian citizen has the statutory right to inspect records and obtain certified copies from public authorities. Applications can be filed online at rtionline.gov.in with a ₹10 fee. The Public Information Officer (PIO) must furnish information within 30 days (or 48 hours if concerning life or liberty). If rejected or ignored, a First Appeal lies within 30 days.",
        "simple_explanation": "Any information held by government departments, municipal corporations, public banks, and public universities can be requested. If the PIO delays or denies without a valid exemption, the Information Commission can penalize the officer ₹250 per day.",
        "important_points": [
            "Nominal ₹10 fee: Just ₹10 application fee (completely free for BPL card holders).",
            "Mandatory 30-day timeline: PIO must provide data or reject under Section 8 exemptions within 30 days.",
            "48-Hour Urgent Clause: If requested information concerns a citizen's life or physical liberty, it must be provided within 48 hours.",
            "First & Second Appeal: File First Appeal within 30 days to the First Appellate Authority (FAA); subsequent Second Appeal to Central/State Information Commission."
        ],
        "next_steps": [
            "Visit rtionline.gov.in (for Central ministries) or state RTI portals.",
            "Draft clear, specific, numbered questions requesting certified copies or inspect records (avoid asking for opinions).",
            "Pay the ₹10 fee online via UPI, net banking, or debit card.",
            "Track registration number; if no reply is received within 30 days, file First Appeal online."
        ],
        "sources": [
            "Right to Information Act, 2005 (Sections 6, 7 - Timelines, 8 - Exemptions & 20 - Penalties)",
            "Supreme Court: CBSE v. Aditya Bandopadhyay (2011)",
            "Central Information Commission (CIC) Guidelines"
        ],
        "confidence": 98
    },
    {
        "id": "const-02",
        "category": "Constitutional & Civil Rights",
        "keywords": ["traffic police", "vehicle check", "police stop", "driving license", "seize vehicle", "traffic rules", "challan"],
        "question": "What are a citizen's legal rights if stopped by traffic police for a vehicle check?",
        "answer": "Traffic police can stop vehicles to check documents and enforce traffic rules, but officers must be in uniform wearing a visible name badge. Only officers of Sub-Inspector rank or above are authorized to issue compounding fines, and police cannot confiscate car keys or physically assault drivers.",
        "simple_explanation": "You are legally permitted to present digital versions of your Driving License, RC, Insurance, and PUC via government-recognized DigiLocker or mParivahan apps. Traffic police cannot force you out of your car without cause or snatch your ignition key.",
        "important_points": [
            "Digital validity: Under Motor Vehicles Rules, original physical documents are not mandatory; DigiLocker / mParivahan digital copies are legally valid.",
            "Compounding fines: Constables or head constables cannot issue spot challans above prescribed limits; a Sub-Inspector (one star or above) is required.",
            "Key snatching illegal: Police officers have no legal authority to forcefully remove car keys from vehicle ignitions.",
            "Breathalyzer test: If alcohol is suspected, police must use a calibrated breathalyzer; refusal can lead to hospital medical examination and Section 185 charges."
        ],
        "next_steps": [
            "Keep documents updated on DigiLocker or mParivahan on your smartphone.",
            "Politely request the officer's name and identity badge if they demand spot cash fines without an e-challan receipt.",
            "Demand an official electronic e-challan or court summons receipt.",
            "If an officer engages in misconduct or extortion, capture video evidence and file a complaint with the Traffic Police Complaints Authority / Vigilance cell."
        ],
        "sources": [
            "Motor Vehicles Act, 1988 (Sections 130, 185 & 207)",
            "Central Motor Vehicles Rules, 1989 (Rule 139 - DigiLocker acceptance)",
            "Ministry of Road Transport and Highways (MoRTH) Circulars on Digital Documents"
        ],
        "confidence": 97
    },
    {
        "id": "const-03",
        "category": "Constitutional & Civil Rights",
        "keywords": ["writ petition", "habeas corpus", "mandamus", "article 32", "article 226", "fundamental rights violation", "high court writ"],
        "question": "What is a Writ Petition (Articles 32 and 226) and what are the five types of writs in India?",
        "answer": "A Writ is a formal constitutional judicial order issued by the Supreme Court (under Article 32) or High Courts (under Article 226) to enforce Fundamental Rights and constitutional due process against state authorities. The five types of writs are: (1) Habeas Corpus (to produce an illegally detained person), (2) Mandamus (commanding a public official to perform a statutory duty), (3) Prohibition (restraining lower courts from exceeding jurisdiction), (4) Certiorari (quashing an illegal order passed by a tribunal/authority), and (5) Quo Warranto (challenging illegal usurpation of a public office).",
        "simple_explanation": "When government authorities, police, or state bodies arbitrarily violate your fundamental rights or refuse to perform their statutory duties, a Writ Petition before the High Court provides direct, high-level constitutional relief.",
        "important_points": [
            "Article 226 broader: High Courts can issue writs for both Fundamental Rights and any ordinary statutory legal right; Supreme Court under Article 32 is strictly for Fundamental Rights.",
            "Habeas Corpus: Most powerful tool against illegal police detention; court orders police to produce the individual alive before the bench within hours.",
            "Mandamus: Used when municipal corporations, universities, or passport offices refuse to process lawful applications.",
            "Certiorari: Quashes administrative or quasi-judicial orders passed in violation of principles of natural justice."
        ],
        "next_steps": [
            "Establish that the opposing party is 'State' or a public authority under Article 12 of the Constitution.",
            "Demonstrate that alternative statutory remedies are either exhausted, ineffective, or causing urgent constitutional injury.",
            "Instruct an advocate to draft and file a Writ Petition (Civil or Criminal) before the jurisdictional High Court."
        ],
        "sources": [
            "Constitution of India (Articles 12, 32 & 226)",
            "Supreme Court: Maneka Gandhi v. Union of India (1978) 1 SCC 248",
            "Supreme Court: Bandhua Mukti Morcha v. Union of India (1984)"
        ],
        "confidence": 99
    },

    # --- TAX, INSURANCE & MOTOR ACCIDENTS ---
    {
        "id": "tax-01",
        "category": "Tax, Insurance & Motor Accidents",
        "keywords": ["mact compensation", "motor accident claim", "sarla verma formula", "road accident death", "third party insurance", "accident tribunal"],
        "question": "How is financial compensation calculated in a fatal road accident before the MACT Tribunal?",
        "answer": "Motor Accident Claims Tribunals (MACT) calculate compensation under Section 166 of the Motor Vehicles Act using the standardized Sarla Verma and Pranay Sethi multiplier formula: (Annual Net Income of Victim + Future Prospects addition [10-50%] - Personal Living Expense deduction [1/3rd to 1/2]) * Multiplier (based on age, scale 18 to 5) + Conventional sums for Loss of Estate (₹15,000), Funeral Expenses (₹15,000), and Loss of Consortium (₹40,000 per dependent).",
        "simple_explanation": "Dependents of road accident victims are entitled to structured statutory compensation from the vehicle's third-party insurance company. Compensation frequently ranges from ₹20 Lakhs to over ₹1 Crore depending on the victim's age and salary.",
        "important_points": [
            "No fault liability: Third-party insurance policy covers unlimited bodily injury or death liability.",
            "Standardized Multiplier: Fixed according to victim's age bracket (e.g. 18 for age 15-25, 17 for 26-30, down to 5 for over 65).",
            "Future Prospects: 50% added to income if victim was under 40 with a permanent job; 40% if self-employed.",
            "No limitation period: Under Section 166(3) as amended in 2019, claims must now be filed within 6 months of the occurrence of the accident."
        ],
        "next_steps": [
            "Procure the Detailed Accident Report (DAR), FIR copy, Site Panchnama, Post-Mortem Report, and vehicle insurance policy details.",
            "Calculate prospective claim amount using our built-in MACT Calculator.",
            "File a Claim Petition before the Motor Accident Claims Tribunal (MACT) within 6 months."
        ],
        "sources": [
            "Motor Vehicles Act, 1988 (Sections 166, 168 & 169 - amended in 2019)",
            "Supreme Court: Sarla Verma v. DTC (2009) 6 SCC 121",
            "Supreme Court: National Insurance Co. Ltd. v. Pranay Sethi (2017) 16 SCC 680"
        ],
        "confidence": 98
    },
    {
        "id": "tax-02",
        "category": "Tax, Insurance & Motor Accidents",
        "keywords": ["insurance rejection", "health insurance claim rejected", "cashless claim denied", "insurance ombudsman", "pre-existing disease"],
        "question": "What legal remedy do I have if an insurance company wrongfully rejects my health or motor insurance claim?",
        "answer": "Under the Insurance Ombudsman Rules 2017 and IRDAI regulations, if an insurer arbitrarily repudiates a claim on pretext of 'non-disclosure of pre-existing disease' or delayed filing, policyholders can: (1) Appeal to the insurer's Internal Grievance Redressal Officer (GRO), (2) File a complaint before the Insurance Ombudsman within 1 year for claims up to ₹30 Lakhs (free of cost), or (3) File a complaint before the District Consumer Commission for deficiency of service.",
        "simple_explanation": "Insurance companies cannot reject valid claims by citing obscure pre-existing conditions that have no nexus to the hospitalization. The Insurance Ombudsman is a fast-track, free tribunal that resolves claims within 3 months.",
        "important_points": [
            "Insurance Ombudsman: Fast-track dispute resolution mechanism covering claims up to ₹30 Lakhs without lawyers or filing fees.",
            "Award binding on insurer: Ombudsman awards are completely binding on the insurance company, while policyholder retains right to reject and approach court.",
            "Nexus requirement: Insurer must prove a direct medical nexus between the undisclosed condition and the cause of hospitalization.",
            "Consumer Forum damages: Consumer courts routinely award full claim amount plus 9% interest and compensation for mental agony."
        ],
        "next_steps": [
            "Submit a formal written grievance to the Insurance Company's Grievance Redressal Officer (GRO).",
            "If unresolved in 30 days, file online before the Insurance Ombudsman on ciob.co.in / bimabharosa.irdai.gov.in.",
            "Alternatively, file an online consumer complaint via e-Daakhil for deficiency in insurance service."
        ],
        "sources": [
            "Insurance Act, 1938 & Insurance Regulatory and Development Authority (IRDAI) Protection of Policyholders' Interests Regulations",
            "Insurance Ombudsman Rules, 2017",
            "Supreme Court: Manmohan Nanda v. United India Assurance Co. Ltd. (2022)"
        ],
        "confidence": 98
    },
    {
        "id": "tax-03",
        "category": "Tax, Insurance & Motor Accidents",
        "keywords": ["section 148", "income tax notice", "reassessment notice", "section 148A", "tax scrutiny", "unexplained investment"],
        "question": "How should a taxpayer legally respond to an Income Tax reassessment notice under Section 148A?",
        "answer": "Under Section 148A of the Income Tax Act 1961 (reformed in Finance Act 2021), the Assessing Officer (AO) cannot directly issue a reassessment notice. The AO must first conduct a preliminary inquiry, provide the taxpayer with all adverse material and information, and issue a Show Cause Notice under Section 148A(b) granting between 7 to 30 days to reply. Taxpayers must verify whether the monetary threshold (₹50 Lakhs for cases beyond 3 years) and approval sanctions are met.",
        "simple_explanation": "Do not panic when you get a Section 148A notice. The tax department must prove they have specific, verified information suggesting income escaped assessment. You have the statutory right to inspect the underlying evidence and submit a detailed factual explanation.",
        "important_points": [
            "Mandatory Section 148A procedure: Failure by the tax department to supply the underlying information renders the notice void ab initio.",
            "Time limits: Assessment can only be reopened up to 3 years from the end of the relevant assessment year, or up to 10 years only if escaped income exceeds ₹50 Lakhs.",
            "Sanction of specified authority: Higher supervisory sanction (Principal Chief Commissioner) is mandatory under Section 151.",
            "High Court writ: If the notice is issued without jurisdiction or beyond statutory time bars, taxpayers can file a Writ Petition under Article 226."
        ],
        "next_steps": [
            "Download the notice, annexures, and case history from the Income Tax e-filing portal (incometax.gov.in).",
            "Verify the assessment year, monetary threshold, and jurisdictional approval under Section 151.",
            "Draft a detailed point-by-point factual reply on the e-filing portal with bank statements, AIS/TIS data, and purchase/sale deeds."
        ],
        "sources": [
            "Income Tax Act, 1961 (Sections 148, 148A, 149 & 151)",
            "Supreme Court: Union of India v. Ashish Agarwal (2022) 444 ITR 1",
            "Delhi High Court: Divya Capital One Pvt. Ltd. v. ACIT (2022)"
        ],
        "confidence": 97
    }
]
