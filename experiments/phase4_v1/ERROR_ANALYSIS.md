# Errors relative to source-designated veracity

| model | fp | fn | fixes_vs_ref | new_errors |
|---|---|---|---|---|
| A | 147 | 147 | 2 | 0 |
| B | 147 | 148 | 2 | 1 |
| C | 150 | 148 | 9 | 11 |
| D | 148 | 145 | 4 | 1 |
| E | 149 | 144 | 7 | 4 |
| F | 203 | 151 | 124 | 182 |
| G | 151 | 149 | 8 | 12 |
| H | 148 | 146 | 3 | 1 |
| nested_selected | 146 | 148 | 6 | 4 |

The reference uses saved Phase 2 character LR predictions. False positives flag source-genuine reviews. False negatives miss source-fake reviews. A changed decision is not evidence that the normalizer corrected meaning. Linguistic error categories to adjudicate include false equivalence, missed spelling variant, product/suffix boundary, emphasis loss, incorrect language tag, and ambiguous short form.
