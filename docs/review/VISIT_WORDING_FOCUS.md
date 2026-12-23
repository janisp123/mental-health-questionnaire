# Short visit forms · wording and keyboard review

23 December 2026 · EXTERNAL-FEEDBACK-001 and E4 · [v0.2.34](../../MH_Public_version/manifest.json) at [a7364a4](https://github.com/janisp123/mental-health-questionnaire/commit/a7364a4fd0a55d366be813d227be34409cf2a636)

The strongest clarification is to remove “still” from M23_06. Someone can answer whether an activity gave them pleasure over the last 28 days without deciding whether that feeling persisted from an earlier period. M23_11 is the next priority because its wording sounds like a request to rank one goal while the form accepts multiple areas.

These are English proposals for review. The eleven items below were compared with the current English, Latvian, Russian and Ukrainian labels and answer rules. No question, translation, scale, report or safety rule changed. A specific wording decision, review of all four languages and compatibility checks would precede implementation.

## Proposed clarifications

| ID | Current English and recall period | Candidate and reason |
| --- | --- | --- |
| M23_06 | “Are there activities that still give you genuine pleasure?” · past 28 days | **High.** “In the past 28 days, did any activities give you genuine pleasure?” Keep the 28-day window visible once. This removes the assumption of continuity. |
| M23_11 | “What would you most like to improve?” · currently | **High.** “Which areas would you most like to improve?” This fits sleep, anxiety or panic, and effects of medicines. Keep the existing multiple-choice cue. The old three-choice limit is already gone. |
| M23_15 | “Was there a difficult experience with care or communication that your doctor should know about?” · any time in life | **Medium.** “Have you ever had a difficult experience getting care or communicating with a healthcare professional that your doctor should know about?” Confirm that the intended scope covers both obtaining care and communication during care. |
| M23_17 | “Would you like to discuss whether sleep investigations or medical tests might be needed?” · currently | **Lower.** “Would you like to ask your doctor whether a sleep study or other tests might help explain your symptoms?” Only use this if the question concerns investigation of symptoms. Preserve the option to decline. |

## Keep the present wording until the purpose is clear

| ID | Current English and recall period | Decision needed |
| --- | --- | --- |
| M23_07 | “Are there people who help you feel connected to life?” · currently | “Connected to life” could mean belonging or having reasons to live. “Are there people who help you feel that you belong?” would cover only the first interpretation. Confirm intent before choosing a narrower phrase. |
| M23_08 | “Do you know what actions help you cope with a crisis or reduce anxiety?” · currently | A single yes cannot distinguish the two. If either is sufficient, consider “Do you know something that helps you get through a crisis or ease anxiety?” with a cue that either counts. Separate answers would require separate IDs and a plan for ambiguous historical responses. |
| M23_22 | “What could make it difficult to get help?” · currently · H “Concerns about side effects” | “Concerns about side effects of medicines” would restrict H to medicines. Confirm the intended scope first. An existing H response must never be treated as evidence of that narrower meaning. |

## Placement and protected wording

| ID | Current item and answers | Review outcome |
| --- | --- | --- |
| M02_01 | “Little interest or pleasure in doing things” · past two weeks · A–D from “Not at all” to “Nearly every day” | The short form shows the item, period and four frequency choices without a shared question stem. The English item resembles the first item in a [published PHQ-9 form, page 6](https://www.mirecc.va.gov/visn16/docs/baseline-packet.pdf#page=6), where frequency is introduced above the list. The [translation plan](../drive-original/165_Translation_plan_EN_RU_v16.md) requires separate provenance checks. Similarity does not establish an authorized instrument version. Verify provenance and all language versions with a qualified reviewer before restoring any shared lead-in. Retain all response meanings. |
| M30_01 | “Over the past 3 months, has your memory become worse than is usual for you?” · A–D | Keep the comparison with the person's usual memory in “Memory and neurological health”. Attention already has a separate topic. Moving this question would also affect which additional questions are offered. |
| M30_05 | “What is your experience of epileptic seizures or similar episodes?” · lifetime · diagnosed, possible without diagnosis, no episodes, uncertain, prefer not to answer | This is an optional neurological history item. The topic already names neurological health. Consider a visual subheading only if readers struggle to locate it. Preserve its routing and the difference between confirmed and possible episodes. |
| M18_20 | “Are you currently preparing to physically harm another person?” · currently · no, yes, uncertain, decline | The current “Anger and impulses” route protects this question from optional branching. Keep preparation distinct from thoughts and intent. B and C both trigger the private reminder. Neither relocation nor safety logic changes are recommended without qualified review. |

## Route checks

The [guided policy](../../src/app/guided/routing.json) and the bundled short form were compared with rendered questions. None of these eleven has an additional parent-answer condition. Topic-level routing still matters.

- M23_11 is always available. A–L are selectable together, M–O are exclusive. M23_06, 07, 08, 15, 17 and 22 require a B, C, D, E or G answer to at least one of M23_01–04 and a choice to see more. Selecting a goal alone does not open them. For M23_06–08, A–D mean no, yes, unsure and decline. M23_15 and 17 also allow E for not applicable. M23_22 allows A–I together and reserves J–L for no obstacles, unsure or decline.
- M30_01 is a core question. M30_05 is offered after opting into follow-ups if B or C is selected on M30_01–04, 07, 13, 24 or 25. M30_13, 24 and 25 appear earlier in the form.
- M02_01 is core and B–D can open the option of more mood questions. M18_20 belongs to the protected route.

The earlier [panic-peak clarification](../../src/questionnaire/panic-peak-clarification.json) and [frequency explanations](https://github.com/janisp123/mental-health-questionnaire/pull/106) are already present. No frequency redesign or optional context field was evaluated here.

## E4 · preserve the existing focus behavior

The current [self form](../../src/app/guided/view.js) already focuses the question heading. The [observer form](../../src/app/observer/observe.js) does the same. A second focus handler could interrupt the private safety dialog. Keep the existing behavior and use the checks below for future changes. The [earlier archive proposal](https://github.com/janisp123/mental-health-questionnaire/pull/114) remains separate.

Offline Chromium 149, 320 × 650 CSS pixels, synthetic inputs only. All four locales passed these checks on the packaged HTML.

1. In the short self form, start with the keyboard. Focus lands on the M06_01 heading. Tab reaches the first radio. Arrow Down selects the past-only answer and focuses the private reminder. Escape returns focus to that radio.
2. Continue, finish early and resume. Focus moves from the second question heading to the partial-report note and back. Enable automatic continuation and select B. The reminder keeps focus beyond one second. After Escape the selected radio regains focus and the next heading receives focus after the delay.
3. For an observer, Tab from the relationship heading reaches the first choice. Enter an out-of-range age, check focus returns to the age input, then correct it. An observed safety concern focuses the dialog. Escape returns to the selected choice. Continue to the next heading.
4. To reproduce the expanded route, choose B for M23_01 and M30_01, accept the extra topics and skip other questions. All eleven reviewed IDs appeared and every displayed step focused its heading. A separate English run skipping every item reached only M23_11, M30_01, M02_01 and M18_20 among the eleven.

Still needed for accessibility sign-off are actual speech checks with NVDA and VoiceOver or TalkBack, plus a physical phone with enlarged text. Check that the question and time window can be heard without duplicate announcements, that keyboard focus stays visible, and that switching language, entering medicines, resuming saved progress and dismissing a reminder do not lose the editing position. The automated checks establish keyboard behavior only. Clinical review, human translation review and device testing remain separate.
