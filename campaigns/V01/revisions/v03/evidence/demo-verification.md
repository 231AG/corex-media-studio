# High School demo verification · V01 v03 planning

**1 December 2026, Monrovia time (UTC).** Chromium 156 and Playwright, two fresh browser contexts with standard HTTPS certificate validation. Desktop was 1440 × 900 and mobile was a touch-emulated 390 × 844. Both used a 2× pixel scale. The desktop check started at 19:26 UTC and the mobile check at 19:28 UTC.

## What a school administrator encounters

Opening the advertised HTTPS domain from a fresh session returned a 307 redirect to the sign-in page. That page returned 200 and showed “Log in as Admin” alongside other public demo roles. The Corex school product page links directly to the High School Admin preset and lists the public WhatsApp number. We used that published preset and its Sign in button to reach the dashboard on desktop and mobile. The advertised domain leads to role selection first. Use “Choose the Admin demo on the sign-in page” in accompanying copy. The public product-page Admin link is a fallback. [Demo entrance](https://demo-school.corexlr.com) · [Official school product page](https://www.corexlr.com/software/school) · [Published Admin preset](https://demo-school.corexlr.com/login?role=admin) · [Official WhatsApp destination](https://wa.me/231770021026)

## What the screens substantiate

| Area | Evidence in the authenticated High School demo | Proposed use |
|---|---|---|
| Fees | The Fees overview includes a Balance due column, a Term selector, Due date and Currency controls. There is also a Fee structures link. | Show a functional header or selector, keeping every balance, student and account value outside the crop. [Fees](https://demo-school.corexlr.com/fees) |
| Attendance | The Attendance page presents a Class selector and a Date control. | Use these adjacent controls to illustrate finding the relevant class register. [Attendance](https://demo-school.corexlr.com/attendance) |
| Grades | The Grades page offers grade books labelled by class and subject. One choice is “Grade 7 A · English”. | Follow one real class/subject entry. [Grades](https://demo-school.corexlr.com/grades) |
| Dashboard and profiles | Admin sign-in reached the dashboard. The Students directory also loaded on desktop. Individual profile content is unnecessary for the three planned demonstrations. | Omit identifiable records and student profile pages. Use a verified module for the product hero. [Dashboard](https://demo-school.corexlr.com/) · [Students directory](https://demo-school.corexlr.com/students) |

Fees, Attendance, Grades and Students returned 200 in both sessions. Each page reported a 1440 px document width on desktop and a 390 px document width in mobile emulation. Real-device touch behavior and social platform overlays remain unverified. These checks document what the administrator can inspect. No fee was charged, attendance marked or grade recorded. The art must keep the visible attribution “High School demo · Admin view”.


## Exploratory source crops

The following lossless crops came from the live Admin interface at 1440 × 900 CSS pixels, device scale 2, after fonts loaded. Only the selected elements were captured. Names, identifiers, individual grades, balances and credentials lie outside the captured regions. The role session remained read-only throughout.

| Capture | Route, time (UTC) and read-only action | Visible proof |
|---|---|---|
| [Fee structures header](fees-table-headings.png) · 1444 × 92 | `/fees`, 19:29. Opened the Fee structures tab from the overview. | Item, Year and term, Applies to, Amount. Use the settled tab view for this action. |
| [Attendance class selector](attendance-class-selector.png) · 640 × 90 | `/attendance`, 19:29. Selected Grade 7 A from 12 grade/section options. A Date control was also visible. | Authentic selector showing Grade 7 A. Bind the crop to a large external “Attendance by class” label. |
| [Class and subject](grades-class-subject.png) · 274 × 90 | `/grades`, 19:29. Isolated the read-only gradebook link by its visible label. | Grade 7 A · English. Retain context with the Grades heading or a larger native-resolution capture at Gate 2. |
| [Fees overview](fees-overview-headings.png) · 2268 × 90 | `/fees`, 19:30. Loaded the default overview in a fresh published Admin session. | Student, Open invoices, Balance due. Frame the two right-hand fields as one native-resolution detail for the proposed fees line. |
| [Attendance register controls](attendance-class-date.png) · 2272 × 142 | `/attendance`, 19:31. Captured the class/date form in its default state. | Class → Choose a class, Date, Open register. This crop offers the task context for the class-selector close-up. |

A second independent visit followed the “Grade 7 A · English” link into its subject detail route and waited for the gradebook to finish loading. The resulting headings were “Student”, “Period 2” and “Semester average so far”. For repeatable capture, start at Grades and choose the visible class/subject. The individual route contains a demo record identifier, so the source reference is recorded as `/grades/subject/{demo-subject}`. Access was read-only.

[Subject gradebook header](grades-detail-headings.png) · 2268 × 90. Captured at 19:32 UTC from the stable subject detail page at the desktop settings above. Visual inspection confirmed all three labels and the exclusion of student rows. Use the two right-hand column headings as a tightly framed detail after the class/subject link.
