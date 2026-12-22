"""Short, subject-specific examples and practical advice for the public site.
Every scenario is illustrative, not a customer case or a claim about a live service.
"""
# slug -> (register heading, workflow heading, advice heading, example heading, example, demo prompt)
SOLUTION_DETAILS = {
    'document-expiry-tracker': (
        'The five fields that make a document register useful', 'Keeping a document register up to date', 'Keep the file in its original location',
        'Example: a supplier document expires on June 30',
        'Put the document name and the purchasing manager in the register. If you need 30 days to request a replacement, review it on May 31. Save a reference to the new document when it arrives.',
        'In the demo, add a Document record called Supplier agreement with a sample owner and a 30-day review window. Sort the list by date to see what needs attention.'),
    'expiration-reminder-software': (
        'Set a deadline and a lead time', 'Choose the right reminder window', 'Different renewals need different lead times',
        'Example: one deadline, three review dates',
        'Suppose a license expires on July 1. A 60-day review falls on May 2, a 30-day review on June 1 and a 7-day review on June 24. Use the longest interval needed to prepare the renewal.',
        'Try the reminder date calculator for several lead times. The demo lets you set a single lead time for each record; it displays the resulting status, but sends no messages.'),
    'employee-certification-tracking': (
        'Record the employee, certificate and date', 'Maintain existing certification records', 'A record is not proof of qualification',
        'Example: scheduling refresher training',
        'An employee has a certificate due to expire on October 15. HR records the expiry date and assigns a supervisor to arrange a refresher before it lapses. Once the replacement certificate arrives, the old reference stays in the company files.',
        'Create a fictional Certificate record for an employee and choose the supervisor as owner. Try Renew to record a replacement date.'),
    'employee-training-tracker': (
        'What belongs in a training record?', 'Recording completed training and refresher dates', 'Tracking does not deliver the course',
        'Example: three employees, one induction',
        'If two new starters have completed induction and one has not, record their completion separately. Do not give the unfinished course a completion date. Use an expiry record for each refresher that actually has a due date.',
        'Download the employee training CSV for completion dates and status. In the demo, a Training record represents a scheduled refresher.'),
    'training-matrix-software': (
        'Rows for employees, columns for training topics', 'Reviewing training coverage', 'Keep the evidence behind the matrix',
        'Example: a workshop training matrix',
        'Use columns for induction, equipment training and the quality process. One operator might have completed induction but still need equipment training. Record each result explicitly rather than treating everyone in a department as trained.',
        'The free matrix CSV shows a people-by-topic layout. The current demo is a deadline register, not a full matrix editor; use it for individual refresher dates.'),
    'skills-matrix-software': (
        'Define what each rating means', 'Identify coverage gaps without guessing', 'Skills are assessed by your own team',
        'Example: finding backup coverage',
        'Rate customer service, inventory and reporting on an agreed 0–3 scale. If only one employee can coach others in inventory, that is a useful cross-training priority. Record the date the skills were last reviewed.',
        'Start with the skills matrix CSV and its sample rating scale. The expiry demo can track the next assessment date; it does not assess a person’s skill level.'),
    'license-expiration-tracking': (
        'Keep a reference to the license', 'Prepare before renewing', 'Check the issuer’s rules',
        'Example: an annual business license',
        'A business license shows an August 31 expiry date. The office manager decides to begin preparation on July 2, 60 days earlier. Record that lead time separately from the official expiry date and keep the original license where it belongs.',
        'Add a fictional License record in the demo or download the license tracking CSV. Change the date with Renew only after confirming the actual replacement.'),
    'contract-renewal-tracking': (
        'Renewal date versus notice deadline', 'Review the contract before making a decision', 'Use the earlier actionable date',
        'Example: a cleaning contract renews July 1',
        'Assume the agreement requires a decision by May 31. Set the actionable deadline to May 31 and retain July 1 in the contract register. That gives the reviewer time to compare service, budget and alternatives; the actual notice rules come from the agreement.',
        'Use the free contract renewal CSV for both dates. In the demo, enter the earlier decision deadline as a Contract record.'),
    'insurance-renewal-tracking': (
        'Record policy references and review dates', 'Prepare information for the broker or provider', 'A tracker cannot confirm coverage',
        'Example: renewal for workshop equipment',
        'If a policy ends September 30, an operations manager might review the equipment list and request renewal information a month earlier. Update the next date only after the insurer or broker confirms the renewal.',
        'Try an Insurance record with a fictional policy name and responsible person. The policy references and provider fields belong in the separate CSV starter.'),
    'permit-expiration-tracking': (
        'Attach dates to the correct permit or site', 'Organize permit follow-up', 'Verify dates with the issuing authority',
        'Example: a location-specific permit',
        'For a business with two premises, use separate records even when both permits have the same name. If one approval expires on November 30, its owner can set a review date based on the renewal process supplied by the authority.',
        'In the demo, use a Document record for a fictional permit and include the site in its name. This is only a date register, not a permit application.'),
    'employee-document-expiry-tracker': (
        'Use an employee reference and document type', 'Review upcoming employee document dates', 'Avoid unnecessary personal details',
        'Example: following up with a department',
        'HR notices that the recorded expiry date for EMP-014 is approaching. It contacts the employee through the business’s normal process and checks the replacement document before updating the register. The tracker does not need an identification number or scan.',
        'Use an invented employee ID and generic document name in the demo. Do not enter real identity details.'),
    'vendor-document-tracking': (
        'One row for each supplier document', 'Follow up with the supplier', 'Keep procurement decisions separate',
        'Example: one contractor, two documents',
        'A contractor provides a service agreement and an insurance document with different review dates. Give each its own record, both assigned to the buyer responsible for the contract. Renewing one must not silently change the other.',
        'Create two Vendor records in the demo with different dates. Search for the contractor name to see them together.'),
    'warranty-tracking': (
        'Record the asset and warranty end date', 'Review warranties before they expire', 'The original terms determine coverage',
        'Example: an office printer',
        'A printer receipt states that the warranty ends September 12. Enter the end date shown on the paperwork, add the office manager and plan a review before that date. Keep the receipt and warranty terms accessible separately.',
        'Add an Asset record in the Warranty category, then use the date calculator to see how long remains.'),
    'equipment-inspection-reminders': (
        'Identify the equipment and scheduled check', 'Update the next service date', 'Follow the appropriate maintenance instructions',
        'Example: recurring workshop service',
        'A workshop sets a service date for machine A based on its maintenance schedule. Give machine B its own entry, even if both have the same service interval. When work is completed, record the next scheduled date for the serviced machine only.',
        'Use two fictional Maintenance records and filter by upcoming or expired dates. The calendar view displays the recorded deadlines.'),
    'visa-expiry-tracker': (
        'Track only the dates needed for follow-up', 'Keep an internal review routine', 'Do not infer immigration status from a date',
        'Example: an internal HR review',
        'An employee provides a document with an expiry date. HR notes the date and chooses an earlier follow-up based on its established process. Any questions about eligibility or renewal must be resolved with the appropriate authority or qualified professional.',
        'Try a generic Document record with a fictional employee ID only. The public demo is not a place to store passport or visa information.'),
    'software-license-renewal-tracker': (
        'Record subscriptions and billing dates', 'Review usage before renewal', 'Check notice and billing terms',
        'Example: deciding whether to keep an app',
        'A team has a subscription due July 15. The account owner reviews active users, actual use and alternatives on June 15. If the plan is cancelled or changed, the register should reflect the confirmed outcome, not simply roll the date forward.',
        'The sample Software subscription record in the demo is a starting point. Edit its date and lead time to see how the status changes.'),
    'due-date-reminders': (
        'Separate a task deadline from its preparation time', 'Review deadlines in a regular routine', 'Check what the reminder actually does',
        'Example: a supplier review next month',
        'Enter a review date of April 30 and a lead time of 14 days. April 16 is the date to begin preparation. If the review moves, update its date instead of leaving an outdated event on the list.',
        'Use the reminder calculator, then enter a sample record with the same deadline in the demo. Export the deadline to a calendar if helpful.'),
    'document-tracking-software': (
        'Decide which document references need review', 'Keep versions and dates consistent', 'Store authoritative files separately',
        'Example: a procedure is replaced',
        'An operations procedure has a new approved revision and a review date next year. Keep the approved version in the document library. The tracker holds the review date and a reference, not the full version history of the file itself.',
        'The document CSV includes a reference column. Use the demo for sample reviews and renewals rather than uploading files.'),
    'compliance-tracking-software': (
        'List the internal follow-up tasks', 'Assign and review responsibilities', 'A completed record is not a compliance certification',
        'Example: an internal evidence review',
        'A team chooses to review training evidence on the first Monday of each month. It assigns an owner and notes the agreed date. Keep actual evidence and sign-off in the organization’s existing approved process.',
        'Enter a fictional internal review as an Other record and use the calendar or overdue filter. There is no automated assessment of regulatory requirements.'),
    'certificate-of-insurance-tracking': (
        'Separate supplier records and certificate dates', 'Request updated information before expiry', 'Insurance documents require independent review',
        'Example: two certificates with different end dates',
        'Two contractors supply certificates with end dates in April and June. Keep each as a separate entry, assigned to the responsible buyer. The buyer follows the appropriate insurance review process when a replacement is received.',
        'Use two sample Vendor records in the Insurance category. Compare the dates in the list, but do not use the demo to decide whether a contractor has valid coverage.'),
}

# slug -> (heading, short workflow specific to the organization, concrete sample)
INDUSTRY_DETAILS = {
    'construction': ('Organize records by site and contractor', 'Use a site or contractor reference in each record name. The site lead reviews training dates; the purchasing team follows up on supplier documents; the workshop owns service dates.', 'Example: workshop service due February 15; site induction refresher due March 1. Keep them separate even if the same manager reviews both.'),
    'transport-logistics': ('Keep fleet records separate from staff records', 'Use a fleet ID for a vehicle or equipment item and an internal employee ID for a training record. Grouping by these references makes it easier to follow up without mixing the two schedules.', 'Example: a vehicle service is due April 10 while a dispatcher’s refresher is due April 22. Review each item with its assigned owner.'),
    'hospitality': ('Organize renewals around hotel departments', 'Housekeeping, facilities and purchasing can use their own category and owner. During a weekly meeting, review the next dates without sending complete staff files between departments.', 'Example: the housekeeping induction refresher is due in March; the facilities team has an equipment service in April.'),
    'small-business': ('Start with ten recurring dates', 'List the insurance renewals, software subscriptions and supplier contracts already on your calendar. Give each one an owner, then decide which date requires a decision rather than just a payment.', 'Example: review the office cleaning agreement before its notice deadline, separate from the billing date for accounting software.'),
    'manufacturing': ('Combine a training schedule with equipment follow-up', 'Keep individual training evidence in the existing records and use a matrix to identify coverage gaps. Give each asset a service schedule, rather than adding its maintenance dates to the training matrix.', 'Example: track an operator’s refresher and a machine’s next service as distinct records with different owners.'),
    'property-management': ('Keep a schedule for each property', 'Use a consistent property reference when naming service agreements, policy reviews and equipment checks. Record the earlier internal decision date when an agreement contains a notice period.', 'Example: a cleaning agreement at Property A and a lift service at Property B both require follow-up in June, but have different responsible people.'),
}

# slug -> (custom heading, actionable Excel tip; formula examples are optional, not included in CSV)
TEMPLATE_DETAILS = {
    'expiry-date-tracker-excel': ('Sort records by days remaining', 'With the expiry date in column D, add a new Days remaining column and enter =IF(D2="","",D2-TODAY()) in the first data row. Format as a number, fill down, and sort from smallest to largest.'),
    'document-expiry-tracker-excel': ('Distinguish a reference from an expiry date', 'Keep a stable document reference in column B. Add a Days remaining column using =IF(E2="","",E2-TODAY()); a negative result indicates the recorded date has passed.'),
    'contract-renewal-tracker-excel': ('Sort by the notice deadline', 'The renewal date is in column D; the notice deadline is in E. To see how many days are left to decide, add a column with =IF(E2="","",E2-TODAY()). Check the real contract before filling either date.'),
    'employee-certification-tracking-spreadsheet': ('Keep more than one certificate per employee', 'Duplicate the internal employee ID for each distinct certificate, not the whole employee profile. If column D contains expiry dates, use =IF(D2="","",D2-TODAY()) in a new column to identify upcoming reviews.'),
    'training-matrix-template': ('Count completed training', 'The sample topics occupy columns C to E. Add a column with =COUNTIF(C2:E2,"Complete") to count finished topics for each person. When you add a topic, adjust the formula range.'),
    'skills-matrix-template': ('Compare skill coverage topic by topic', 'For the sample skills in columns C to E, =COUNTIF(C2:E2,">=2") counts skills rated independent or able to coach. The count only summarizes your chosen assessment scale.'),
    'employee-training-tracker-excel': ('Leave unknown dates blank', 'Use column F for completion status and column D for the refresher date. Filter by Complete before reviewing upcoming refreshers so a blank date does not look like an overdue course.'),
    'license-tracking-spreadsheet': ('Filter licenses by owner', 'Filter the Owner column to review only records assigned to a particular person. If you add a Days remaining column, use =IF(D2="","",D2-TODAY()) and confirm the official expiry dates first.'),
    'insurance-renewal-template': ('Plan a review before the policy ends', 'Column D contains the renewal date and column E contains the earlier review date. If a 30-day internal lead time is appropriate, an optional formula for E2 is =IF(D2="","",D2-30). Confirm the actual arrangements separately.'),
    'warranty-tracker-template': ('Highlight the warranties that end soon', 'The warranty end date is in column D. Add a numeric Days remaining column using =IF(D2="","",D2-TODAY()), then apply conditional formatting to the negative values and upcoming dates.'),
    'vendor-document-template': ('Separate received documents from open requests', 'Use one row per supplier document. Filter by Status to find requests that are still open, and use column E to sort the review or expiry dates for the documents already received.'),
}

# Distinct, compact examples for guides; existing instructions remain intact.
GUIDE_DETAILS = {
    'how-to-track-expiration-dates': ('A simple weekly review', 'If a document expires June 30 and needs 30 days to replace, treat May 31 as the review date. The date you must act can be earlier than the date printed on the document.'),
    'excel-expiration-date-reminder': ('Check the status against a known date', 'An expiry date of July 1 compared with June 1 leaves 30 calendar days. Try a current or past date as well, and check that blank cells remain blank before using your sheet.'),
    'employee-training-records': ('Example: an unfinished induction', 'Use separate training rows for each new starter. If one person has not completed induction, leave the completion date blank and mark the status as Not started or In progress.'),
    'skills-matrix-vs-training-matrix': ('An example of the difference', 'Someone may have completed a customer service course without yet being able to handle every customer request independently. Keep the course completion in the training matrix and the agreed assessment in the skills matrix.'),
    'contract-renewal-checklist': ('Two dates to copy from an agreement', 'For an agreement that renews July 1 with a May 31 decision deadline, the review must be scheduled around the earlier date. The example does not establish a notice period for any real contract.'),
    'expiry-tracking-without-complex-software': ('Try the smallest possible migration', 'Use five fictional expiry records to compare the status filter and CSV export with your existing process. Do not move real documents or rely on automatic alerts until a production service is available.'),
}
