# Source for the filter action

On 14 December 2026 at 10:31 UTC, the [public Accountant demo](https://demo-finance.corexlr.com/login?role=accountant) returned the same Transport / Fuel expense after applying the filters. No financial record was created or edited. The only form submission other than sample sign-in used GET. An outstanding browser request reported a closed page during teardown after the captures and row check had completed.

Playwright used Chromium at 1050 × 950 CSS pixels and 3× scale. On [Transactions](https://demo-finance.corexlr.com/transactions) the sequence was as follows.

1. Capture [All types](type-neutral.png), [All accounts](account-neutral.png) and the [Filter button](filter-button.png) from the same form.
2. Select [Mobile money (LRD)](account-selected.png), then [Expense](type-selected.png). Both PNGs match the corresponding [Gate 2 controls](../../../evidence/refinement-g2/README.md) by SHA-256.
3. Apply Filter. Check that the two selections persist and that the table contains Transport / Fuel / −L$3,300.00. The motion uses the approved [native row](../../../evidence/refinement-g2/fuel-row.png) and [amount](../../../evidence/refinement-g2/fuel-amount.png).

The sequence is an edited demonstration of those steps with original control images, a motion-designed pointer and highlights. The button occupies the lower part of the close-up until the result replaces it. The edit omits the open menus and other transactions. The [earlier Shop sales record](../../../evidence/gate-b-v01/README.md) is a separate example. Neither screenshot connects these payments or implies automatic imports. The [contact check](../../../planning/refinement-v01/product-evidence.md) supplies the short demo address and WhatsApp number.
