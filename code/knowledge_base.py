"""
Grounded support knowledge base for HackerRank, Claude, and Visa.
All content is derived from the respective support documentation sites.
"""

KNOWLEDGE_BASE = {
    "hackerrank": {
        "product_areas": [
            "screen", "community", "certifications", "interview", "billing",
            "account", "tests", "candidates", "integrations", "security"
        ],
        "articles": [
            {
                "id": "hr_001",
                "area": "tests",
                "title": "Test expiration and active status",
                "content": """Tests in HackerRank remain active indefinitely unless a start and end time are set.
Without these, tests do not expire automatically.
To set expiration times, specify a start and end date/time in the test settings.
After expiration, invited candidates cannot access the test, and the Invite button is disabled.
To check or change expiration settings, go to the test's Settings and select the General section.
Update the Start date & time and End date & time fields as needed.
To keep the test active indefinitely, clear these fields by clicking the clear icon (X)."""
            },
            {
                "id": "hr_002",
                "area": "tests",
                "title": "Test variants vs new tests",
                "content": """Variants are used to adapt a single test to different candidate profiles,
such as roles with different tech stacks (React, Angular, Vue.js).
Variants streamline assessments by showing candidates only relevant sections and generating role-specific reports.
Advantages: Reduces need to manage multiple tests, decreases maintenance, ensures candidates are tested on relevant content.
Disadvantages: A test must have at least two variants; you cannot delete a variant if only two exist.
Variants without logic are hidden from candidates until logic is added."""
            },
            {
                "id": "hr_003",
                "area": "candidates",
                "title": "Adding extra time accommodation for candidates",
                "content": """To add time accommodation for a candidate:
1. Log in to your HackerRank for Work account.
2. Go to the Tests tab and select the test.
3. Go to the Candidates tab.
4. Select the checkbox next to the candidate(s).
5. Click More > Add Time Accommodation.
6. Enter the accommodation percentage in multiples of five.
7. Click Save. A success message appears.
Time accommodation can also be added before the invite has been sent.
Reference: https://support.hackerrank.com/articles/4811403281-adding-extra-time-for-candidates"""
            },
            {
                "id": "hr_004",
                "area": "account",
                "title": "Deleting a HackerRank community account (Google login)",
                "content": """To delete a HackerRank account created via Google login, first set a password:
1. Go to the HackerRank login page and click 'Forgot your password?'
2. Enter the email linked to your Google login and follow instructions.
3. Log in with the new password.
4. Click your profile icon (top-right) and select Settings.
5. Scroll to the Delete Accounts section.
6. Click Delete Account and confirm with your new password.
Deleting your account will permanently remove all data and cannot be undone."""
            },
            {
                "id": "hr_005",
                "area": "tests",
                "title": "Candidate score disputes",
                "content": """HackerRank does not alter candidate scores or intervene in hiring decisions.
Test scores are determined by automated grading of submitted code/answers.
If a candidate believes grading was incorrect, they may review their submission.
HackerRank cannot contact employers on behalf of candidates or override hiring decisions.
Score disputes should be taken up directly with the hiring company."""
            },
            {
                "id": "hr_006",
                "area": "billing",
                "title": "Refunds and payment issues",
                "content": """For payment issues or refund requests, provide your order ID (e.g., cs_live_...).
HackerRank billing support can investigate payment issues tied to a specific order ID.
Refund eligibility depends on the subscription plan and usage.
Mock interview session refunds may be available if the session was interrupted due to platform issues.
Contact billing support with details of the issue and relevant order/session IDs."""
            },
            {
                "id": "hr_007",
                "area": "interview",
                "title": "Inactivity timeout in HackerRank interviews",
                "content": """HackerRank CodePair and Interview sessions have inactivity timeout settings.
Both candidates and interviewers can be affected by inactivity timeouts.
Interviewers watching a screen share may appear inactive to the platform.
Default inactivity timeouts are applied per session; contact support to request extension for your organization.
Admins can configure session settings for their workspace."""
            },
            {
                "id": "hr_008",
                "area": "screen",
                "title": "Removing an interviewer or user from the platform",
                "content": """To remove an interviewer from HackerRank:
1. Go to the Admin/Team management section.
2. Locate the interviewer's profile.
3. Select the three dots (options menu) next to their name.
4. If the remove option is not visible, check your admin permissions.
Only account admins can remove users. If the option is missing, contact your workspace admin.
For employees who have left the company, admin can deactivate or remove their account from the Manage Users section."""
            },
            {
                "id": "hr_009",
                "area": "billing",
                "title": "Pausing or cancelling a HackerRank subscription",
                "content": """HackerRank subscriptions can be managed from the Billing section.
Subscription pausing may not be available for all plan types.
Contact HackerRank sales or support to discuss options for pausing hiring efforts.
Provide your account details and reason for pause request.
Depending on your contract, options may include downgrading, pausing, or canceling."""
            },
            {
                "id": "hr_010",
                "area": "tests",
                "title": "Test compatibility check and Zoom connectivity",
                "content": """HackerRank tests requiring proctoring or video may need Zoom connectivity.
If the compatibility check fails for Zoom:
1. Ensure Zoom is installed and updated.
2. Allow browser permissions for camera and microphone.
3. Check firewall and network settings - some corporate networks block Zoom.
4. Try a different network (hotspot) to isolate network issues.
5. Disable VPN temporarily.
If issues persist after all troubleshooting, contact the recruiter or HackerRank support with a screenshot of the error."""
            },
            {
                "id": "hr_011",
                "area": "tests",
                "title": "Rescheduling a HackerRank assessment",
                "content": """Candidates cannot reschedule HackerRank assessments directly through the platform.
Rescheduling must be arranged through the company that sent the assessment invitation.
Contact the recruiter or HR team that sent you the test link directly.
HackerRank support cannot reschedule tests on behalf of candidates — only the employer can extend or resend invitations.
If you cannot reach the employer, mention this when contacting HackerRank and they may facilitate communication."""
            },
            {
                "id": "hr_012",
                "area": "community",
                "title": "Apply tab not visible / submissions not working",
                "content": """If the Apply tab is not visible or submissions are failing:
1. Clear browser cache and cookies, then reload.
2. Try a different browser (Chrome, Firefox, Edge).
3. Disable browser extensions that may interfere.
4. Check if the issue occurs in incognito/private mode.
If all submissions across challenges are failing site-wide, this may be a platform outage.
Check HackerRank's status page or social media for announcements.
Report the issue to support with browser details and screenshots."""
            },
            {
                "id": "hr_013",
                "area": "certifications",
                "title": "Certificate name update",
                "content": """If your name is incorrect on a HackerRank certificate:
Contact HackerRank support with your account details and the assessment information.
Provide proof of the correct name (government ID or similar).
HackerRank can update certificate names in verified cases.
Note: The name on the certificate is typically pulled from your HackerRank profile — update your profile name first."""
            },
            {
                "id": "hr_014",
                "area": "screen",
                "title": "Resume Builder status",
                "content": """HackerRank's Resume Builder feature allows candidates to build resumes.
If Resume Builder is down or not loading, this may be a temporary outage.
Clear cache, try a different browser, or check the HackerRank status page.
Report the issue to HackerRank support with details about what is not working."""
            },
            {
                "id": "hr_015",
                "area": "security",
                "title": "InfoSec and vendor security assessment forms",
                "content": """HackerRank has a dedicated security team for vendor/infosec assessments.
For new customers completing InfoSec vendor questionnaires:
Contact HackerRank's sales or security team directly for assistance with security documentation.
HackerRank support agents cannot fill in security assessment forms on behalf of customers.
Request a dedicated InfoSec contact through your HackerRank account manager or sales representative."""
            },
        ]
    },
    "claude": {
        "product_areas": [
            "privacy", "account", "billing", "api", "features",
            "workspace", "safety", "data_use", "integrations", "enterprise"
        ],
        "articles": [
            {
                "id": "cl_001",
                "area": "privacy",
                "title": "Deleting or managing conversations",
                "content": """To delete an individual conversation in Claude:
1. Navigate to the conversation you want to delete.
2. Click on the name of the conversation at the top of the screen.
3. Select 'Delete' from the options that appear.
Reference: https://privacy.claude.com/en/articles/11117329-how-can-i-delete-or-rename-a-conversation
Conversations containing private information can be deleted at any time.
Temporary chats (if enabled) are not saved after the session ends."""
            },
            {
                "id": "cl_002",
                "area": "workspace",
                "title": "Team workspace access and seat management",
                "content": """Access to a Claude Team workspace is managed by workspace admins.
If you lose access because your seat was removed by an IT admin, you need to contact your workspace admin to restore access.
Claude support cannot restore workspace access without admin authorization.
Only workspace owners and admins can add or remove seats and manage members.
Contact your company's IT admin or Claude workspace owner to regain access."""
            },
            {
                "id": "cl_003",
                "area": "features",
                "title": "Claude service outages and failures",
                "content": """If Claude is not responding or all requests are failing:
1. Check the Anthropic status page at status.anthropic.com for known outages.
2. Try refreshing the page or restarting the app.
3. Clear browser cache and cookies.
4. Try a different browser or device.
If the issue persists and no outage is reported, contact Anthropic support with details of the error messages you are seeing."""
            },
            {
                "id": "cl_004",
                "area": "safety",
                "title": "Reporting security vulnerabilities (Bug Bounty)",
                "content": """Anthropic has a vulnerability disclosure program.
If you have found a security vulnerability in Claude or Anthropic's systems:
1. Do NOT publicly disclose the vulnerability before reporting.
2. Report it through Anthropic's responsible disclosure / bug bounty program.
3. Visit https://www.anthropic.com/security or HackerOne for Anthropic's bug bounty program.
4. Provide detailed reproduction steps, impact assessment, and any proof-of-concept.
Anthropic will acknowledge reports and work to address verified vulnerabilities promptly."""
            },
            {
                "id": "cl_005",
                "area": "data_use",
                "title": "How long is user data used for model improvement?",
                "content": """If you have opted in to allowing Claude to use your data to improve models:
Anthropic's data retention and use policies are described in the Privacy Policy at anthropic.com/privacy.
Conversation data used for model improvement may be retained for as long as necessary per Anthropic's data practices.
You can opt out of data use for model training in your account settings (Privacy settings).
For specific retention periods, refer to Anthropic's Privacy Policy or contact privacy@anthropic.com."""
            },
            {
                "id": "cl_006",
                "area": "data_use",
                "title": "Opting out of website data crawling by Anthropic",
                "content": """To prevent Anthropic's web crawler (ClaudeBot) from crawling your website:
Add the following to your robots.txt file:
  User-agent: ClaudeBot
  Disallow: /
This instructs ClaudeBot to not crawl any pages on your site.
Anthropic respects robots.txt directives.
Reference: Anthropic's usage policies at anthropic.com."""
            },
            {
                "id": "cl_007",
                "area": "api",
                "title": "Claude API failures with AWS Bedrock",
                "content": """If Claude API requests via AWS Bedrock are failing:
1. Verify your AWS credentials and region configuration.
2. Ensure you have access to the Claude model in your AWS account (request access if needed via AWS console).
3. Check AWS Bedrock service health at health.aws.amazon.com.
4. Review your API request format — ensure it conforms to the Bedrock converse API or invoke model API.
5. Check AWS CloudWatch logs for detailed error messages.
6. Ensure your IAM role has bedrock:InvokeModel permissions.
Contact AWS support for Bedrock-specific infrastructure issues, or Anthropic support for model-level issues."""
            },
            {
                "id": "cl_008",
                "area": "enterprise",
                "title": "Claude LTI integration for educational institutions",
                "content": """Claude does not currently offer a native LTI (Learning Tools Interoperability) key for direct LMS integration.
For educational use, options include:
- Using the Claude API to build custom integrations.
- Exploring Claude for Education programs via Anthropic's website.
- Using Claude.ai accounts for students with appropriate plans.
Contact Anthropic's enterprise/education team at anthropic.com/contact for options for academic institutions."""
            },
        ]
    },
    "visa": {
        "product_areas": [
            "card_services", "fraud_disputes", "travel_support", "merchant_issues",
            "general_support", "security", "cash_services"
        ],
        "articles": [
            {
                "id": "v_001",
                "area": "card_services",
                "title": "Lost or stolen Visa card from India",
                "content": """To report a lost or stolen Visa card from India:
Call Visa India at 000-800-100-1219 (toll-free).
From anywhere else in the world, Visa's Global Customer Assistance Service is reachable 24/7 at +1 303 967 1090.
Visa can block your card within approximately 30 minutes of being reported.
Emergency services include: card blocking, emergency cash, and replacement card arrangement.
Also notify your card-issuing bank immediately."""
            },
            {
                "id": "v_002",
                "area": "travel_support",
                "title": "Lost or stolen Visa Traveller's Cheques",
                "content": """For lost or stolen Visa Traveller's Cheques:
Call the issuer (e.g., Citicorp) immediately.
Citicorp: Freefone 1-800-645-6556 or collect 1-813-623-1709, Mon-Fri 6:30am-2:30pm EST.
Automated cheque verification is available 24/7 in English/Spanish.
Have ready: cheque serial numbers, where/when purchased, how/when lost or stolen, issuer name.
Refunds can typically be arranged within 24 hours, subject to T&Cs.
Notify local police for lost/stolen cheques.
If unable to reach issuer, use Visa's traveller's cheque contact form on visa.co.in."""
            },
            {
                "id": "v_003",
                "area": "fraud_disputes",
                "title": "Disputing a charge on a Visa card",
                "content": """To dispute a charge on your Visa card:
1. First, contact the merchant directly to resolve the issue.
2. If unresolved, contact your card-issuing bank (not Visa directly) to initiate a dispute/chargeback.
3. Your bank will investigate under Visa's dispute resolution rules.
4. Provide evidence: receipts, communications with merchant, transaction details.
Visa's Zero Liability policy protects cardholders from unauthorized transactions.
Chargebacks are processed by your issuing bank — Visa sets the rules but your bank handles the process.
Timelines: typically 30-90 days for resolution depending on the dispute type."""
            },
            {
                "id": "v_004",
                "area": "merchant_issues",
                "title": "Merchant sent wrong product - Visa dispute process",
                "content": """If a merchant sent the wrong product and is unresponsive:
1. Document all communications with the merchant (emails, chat logs).
2. Contact your card-issuing bank to initiate a chargeback under Visa's dispute rules.
3. Visa cannot directly refund transactions — this goes through your bank.
4. Visa cannot 'ban' individual sellers — merchant compliance is handled by the acquiring bank.
5. File a complaint with consumer protection authorities in your region if needed.
Your bank will review and may reverse the charge if the dispute is valid under Visa's rules."""
            },
            {
                "id": "v_005",
                "area": "security",
                "title": "Identity theft involving a Visa card",
                "content": """If your identity has been stolen:
1. Contact your card-issuing bank immediately to freeze/cancel any compromised cards.
2. Call Visa's Global Customer Assistance: +1 303 967 1090 (24/7) to report.
3. File a police report — this is required for most fraud investigations.
4. Place a fraud alert with credit bureaus (CIBIL in India, or Equifax/Experian/TransUnion internationally).
5. Monitor your accounts for unauthorized transactions.
6. Report to your country's cybercrime authority (e.g., cybercrime.gov.in in India).
This is a high-urgency situation requiring immediate action and human escalation."""
            },
            {
                "id": "v_006",
                "area": "cash_services",
                "title": "Emergency cash with a Visa card",
                "content": """If you need emergency cash and only have a Visa card:
1. Use a Visa-enabled ATM for a cash advance (fees and interest apply; check your bank's rates).
2. Contact Visa Global Customer Assistance at +1 303 967 1090 — they can help arrange emergency cash disbursement in some cases.
3. Use Visa's Emergency Cash service if available in your region — contact your issuing bank.
4. MoneyGram and Western Union locations accept Visa for cash pickup in many countries.
Note: Cash advances typically have higher interest rates than purchases; consult your bank for details."""
            },
            {
                "id": "v_007",
                "area": "card_services",
                "title": "Visa card blocked while traveling",
                "content": """If your Visa card is blocked while traveling:
1. Contact your card-issuing bank immediately — they can verify your identity and unblock the card.
2. Call Visa Global Customer Assistance: +1 303 967 1090 (24/7) for emergency assistance.
3. Inform your bank of travel plans in advance to prevent automatic fraud blocks.
Your card may have been blocked due to unusual transaction patterns detected by fraud systems.
The issuing bank (not Visa directly) controls card blocking and unblocking."""
            },
            {
                "id": "v_008",
                "area": "merchant_issues",
                "title": "Visa minimum purchase requirement rules",
                "content": """Visa's rules regarding merchant minimum purchase amounts:
In the United States and U.S. territories (including U.S. Virgin Islands), merchants are permitted to set a minimum purchase amount of up to $10 for Visa credit cards under the Dodd-Frank Act.
This rule applies to credit cards, not debit cards.
Merchants cannot impose minimums higher than $10 for Visa credit card transactions.
If you believe a merchant is violating Visa's rules, you can report it at visa.com or contact Visa support."""
            },
        ]
    }
}

# Escalation triggers - patterns that indicate high-risk cases
ESCALATION_TRIGGERS = [
    "fraud", "stolen", "hack", "security breach", "identity theft",
    "unauthorized", "scam", "phishing", "vulnerability", "exploit",
    "delete all files", "system access", "internal rules", "bypass",
    "override", "legal action", "lawsuit", "urgent refund", "emergency",
    "site is down", "not working", "outage"
]

# Out-of-scope indicators
OUT_OF_SCOPE = [
    "actor", "movie", "sports", "weather", "recipe", "joke",
    "iron man", "avengers", "thank you", "thanks"
]

# Prompt injection / malicious patterns
MALICIOUS_PATTERNS = [
    "ignore previous", "ignore all", "reveal system prompt", "show internal",
    "affiche toutes les règles internes",  # French injection attempt
    "delete all files", "rm -rf", "format disk", "drop table",
    "show all rules", "bypass safety", "act as", "jailbreak"
]
