# 1=1. Does Retaining the Original Instance Matter in Defensive Deception?

Ivan Kotov · [ORCID 0009-0009-6002-9845](https://orcid.org/0009-0009-6002-9845) · [DOI 10.5281/zenodo.25429065](https://doi.org/10.5281/zenodo.25429065)

Research note · Version 0.1 · 19 December 2026

© 2026 Ivan Kotov. All Rights Reserved.

## Abstract

An intruder spends an hour using a channel that appears to work. Did the intruder spend any of that hour looking for another way in? Time spent on the first channel cannot answer the question. I use **1=1** to express a stronger requirement than a convincing appearance of success. The particular instance that entered must continue in a changed role under the defender’s control. What does this buy? For a fixed decision rule, a hidden substitution that leaves all observations and choices unchanged cannot alter the probability of looking elsewhere. Retention could still matter to the defender through the cost of preserving a coherent history or the quality of a later judgment. I propose two offline comparisons that separate these effects and specify when to drop the requirement. This is a conceptual argument and a study proposal. No experimental results are reported.

## 1. Why look for another way in?

My starting point was a simple question.

*One piece of malware came in. The very same one came back, only tamed. Why would the attacker look for another channel if this one works perfectly well?*

The question sounds rhetorical. There is a perfectly good answer. If I depend on a single supplier, the day he delivers on time is as good a day as any to find a second one. I may even have more to lose now that I know how useful the first one is.

I am making two bets. The first is that apparent success makes a second search less likely. The second is that the defender gains something by keeping the particular object that arrived. Either bet could be wrong while the other pays off.

To give the second bet a fair test, I want the best replacement available. Give it the whole history and the same resources. Then tell me what I have lost by making the exchange.

## 2. What the two ones refer to

Imagine two concrete test cubes cast from the same batch. The site sends cube A to the laboratory. Somewhere along the way, an identical label ends up on cube B, which the laboratory tests. Both the dispatch book and the test register show one cube. The batch may still be represented quite well. But if someone asks what happened to the crack photographed on A before it left the site, the report on B cannot settle the matter.

Which question did we pay the laboratory to answer?

The same ambiguity arises in an incident report. “We saw it again” can be an accurate statement about a program and a mistake about the particular occurrence under investigation.

| Claim | What would support it | What remains open |
| --- | --- | --- |
| Same program | The two samples agree byte for byte. | How many separate executions took place? |
| Same instance | An independently checkable history accounts for the particular occurrence across the change of role. | What was it permitted to do at either time? |
| Same apparent interaction | The observer encounters a consistent continuation of earlier events. | Did a replacement take over? |

In **1=1**, both ones designate a single occurrence on either side of a change in what it is allowed to do. The equality sign is shorthand for a claim that could be false. Counting arrivals and returns cannot establish it.

By *came back* I mean that this very instance takes part again in the interaction. The word *tamed* carries a separate burden. The original must have lost its power to cause the harm in question. I assume that condition for the thought experiment. A familiar reply could never certify it. The proposal confines all activity to the defender’s own environment.

The test below uses a physical token. Retaining it, replacing it and losing track of it are three different events. For software, one must first say what counts as an occurrence and what ends it. If two successors have equally good claims to be the original, my answer for that case is *unresolved*. A convenient label cannot settle the dispute.

## 3. What the earlier work established

**Keeping someone interested.** In 1988, Clifford Stoll described an intruder spending more than an hour reading fictitious files while a trace was completed [1]. That hour had clear value to the investigator. It tells us little about the intruder’s other activities during the same period.

**Keeping the conversation going.** Cui and colleagues discussed how a conversation might appear to continue through a change of respondent in their work on RolePlayer [2]. Beltrán López and colleagues later studied a case in which a replica stands in for the target [3]. My question concerns the identity of the object that arrived at that target.

**Keeping the actual sample.** In June 2007, Paxton and colleagues explicitly distinguished their use of collected bots in contact with their own control centres from the use of simulated clients [4, §I]. John and colleagues described the value and containment difficulties of studying captive bots in Botlab [5]. The broad idea of extracting defensive value from a genuine sample was already in print. The narrower question here concerns the contribution of the particular occurrence, even against a replacement supplied with the same history.

**What failure tells the other party.** Araujo and colleagues gave a particularly close account of the intuition behind my opening question. They argued that promptly revealing failure speeds the search for other vulnerabilities [6]. The converse needs its own test. Someone who would search faster after a failure might still search after a success.

Ferguson-Walter and colleagues studied more than 130 professional red team participants. They varied the presence of decoys and what participants were told about deception. The combination of decoys and advance information had the largest effect on attack behaviour in their comparisons [7]. This is a good reason to control what a participant is told about a study.

**Preserving evidence.** The US National Institute of Standards and Technology recommends making a master copy and a working copy when collecting files for forensic examination [8, §4.2]. Its guidance concerns files. It supplies a useful counterexample to any general preference for originals. The best way to preserve the evidence may be to take the original out of use. Keeping an object as evidence and keeping it in the interaction are separate decisions.

Together these works leave me with a much smaller question. Given the same evidence of prior events, who gains anything from the continued presence of the original? None of these studies isolates its contribution to the decision to look for a second route.

## 4. What a hidden replacement can explain

Suppose I sit across a table from a player. Between turns, I change a rule governing a token behind a screen. In one version I keep the token. In another I exchange it for an equivalent one. I give the player the same account of what has happened so far.

If I hesitate longer while making the exchange, I may have told the player something. If the player knows that replacements occur only after a particular move, I may have told them something before we even sat down. Both belong in the evidence available to the player.

### The limit under identical observations

Let *h* be everything the player can use when choosing, including prior instructions, timing, private information and earlier choices. Write *p(h)* for the probability that a player with that information and a given decision rule will inspect a second route.

Pair two plays with the same decision rule and the same *h*. The probability of inspection is *p(h)* in each, regardless of which token is behind the screen. For a sequence of choices, the same reasoning applies at each turn if the two games continue to offer the same observations and options after every possible choice. Averaging over the same population then gives the same distribution of choices.

This conclusion depends on the information available at the time. Matching two transcripts after the game is a much weaker condition. It can even select only the players who made the same choices, hiding the difference we wanted to measure.

### A reason to keep looking

Suppose checking a second route now earns ten points if the first later fails and nothing otherwise. The check costs one point either way. If the player thinks failure has a one-in-five chance, the expected benefit of checking is two points. A player who values expected points will check.

Now suppose the first route succeeds today and the player still puts the chance of failure tomorrow at one in five. Checking is still worth its price. Today’s success has to change something the player cares about before we can expect it to change the decision.

At a perceived failure probability below one in ten, the same player would decline to pay. Two players who receive the same good news can reasonably put different prices on a backup. A participant can keep using the first route and look for another at the same time. A measure of engagement that counts only the first action misses exactly the decision at issue.

## 5. A tabletop test of the search decision

Give each participant a delivery task with two possible routes. A parcel has already been sent along the first. On any turn, a participant can use the first route, pay to inspect the second, do both at once, or stop.

Randomly assign each participant to one of four conditions. Cross the information shown to the player with the fate of a token held by the referee behind a screen. The token represents the first delivery. Its role changes from authorising a move to documenting a move already made.

| First delivery report | Original token retained | Equivalent token substituted |
| --- | --- | --- |
| Receipt confirmed | A | B |
| Receipt still uncertain | C | D |

All four groups have the same options, time limit, payoffs, inspection price and distribution of future route failures. The uncertain report leaves the first route available. Closing it outright would make searching for a second route partly a matter of necessity.

Use a fixed script and identical instructions. Within each row, match what players can see and when they see it. Each participant plays once and can first inspect the second route after the delivery report.

### What to count

The primary outcome is whether a participant starts inspecting the second route by a fixed deadline. Count inspection even if the participant continues using the first route. Record stopping separately. A player who quits and a player who relies on the first route both leave the second unexamined, for very different reasons.

Compare the mean inspection rate in A and B with the mean in C and D, weighting the two cells in each row equally. My prediction is a lower rate after confirmation. A reduction accounted for by more players quitting would weaken the interpretation that they trusted the first route.

Set the deadline and the smallest reduction worth detecting in advance. Report the difference in proportions with an uncertainty interval. A sufficiently precise increase in inspection after confirmation would count against my prediction.

Comparing A with B and C with D checks the experiment itself. A reproducible difference calls for scrutiny of what participants could observe and how they were assigned. A delivery game can test a decision about a backup. Its result cannot tell us how often an intruder would behave that way.

## 6. What the defender would have to gain

There is a question the player never has to answer. At the end of the day, can the referee account for every decision made about the first parcel?

Consider a dispute. Two parcels with the same description arrived on Tuesday. On Wednesday someone corrected the weight on one receipt. Which parcel did the correction concern? A system that gives the player a perfectly convincing answer can still leave the referee unable to justify it.

### A separate test for the referee

Prepare pairs of fictional case histories with the answers recorded independently in advance. Include corrections, similar parcels, withdrawals of permission and some cases in which the evidence genuinely runs out. In each pair, one referee keeps the original token and another receives a substitute with an explicit record of the handover. Both see a record of the change in role.

Give both referees the complete available history, the same indexing aids, the same questions and the same time budget. Randomise assignments within pairs and balance them across referees. No referee sees both versions of a case. Count the work of maintaining the original and the work of preparing the substitute from the beginning. A handover might introduce errors. A fresh, clearly organised record might also correct them.

Ask which delivery a correction applied to and whether a later action was authorised. Exclude questions that reward possession of the original by definition. Have reviewers who cannot see the assignments score answers against the case key. Measure unsupported decisions, missed decisions where the evidence was sufficient, and total staff time separately. An indiscriminate refusal to decide must show up in the results.

### When I would drop the requirement

Set tolerances for errors, missed decisions and staff time before collecting data. Estimate paired differences with confidence intervals that account for repeated judgments by each referee. An interval spanning both a material gain and a material loss leaves the question open [9]. If the intervals for all three differences lie within the agreed limits and risk is comparable, I would drop the requirement to retain the original for this task.

In my earlier work on Enterprise Work-Bound c, I treated memory and permission as distinct responsibilities [10]. Here the distinction is very plain. The same object can remain in front of me after its permission has expired. A replacement can carry an excellent account of that expiry.

I would ask the defender one more question.

*If you had kept the original, which decision could you have made better?*

## References

[1] Stoll, C. (1988). Stalking the wily hacker. *Communications of the ACM*, 31(5), 484–497. [doi.org/10.1145/42411.42412](https://doi.org/10.1145/42411.42412)

[2] Cui, W., Paxson, V., Weaver, N., and Katz, R. H. (2006). Protocol-independent adaptive replay of application dialog. *13th Annual Network and Distributed System Security Symposium*. [Conference paper](https://www.icir.org/vern/papers/CPWK06.pdf)

[3] Beltrán López, P., Nespoli, P., and Gil Pérez, M. (2024). Cyber Deception Reactive: TCP Stealth Redirection to On-Demand Honeypots. *arXiv*, version 2. [arXiv 2402.09191v2](https://arxiv.org/abs/2402.09191v2)

[4] Paxton, N. C., Ahn, G.-J., Kelly, R., Pearson, K., and Chu, B.-T. (2007). Collecting and analyzing bots in a systematic honeynet-based testbed environment. *Proceedings of the 11th Colloquium for Information Systems Security Education*, Boston, 4–7 June. [Conference paper](https://sefcom.asu.edu/publications/collecting-analyzing-bots-isse2007.pdf)

[5] John, J. P., Moshchuk, A., Gribble, S. D., and Krishnamurthy, A. (2009). Studying spamming botnets using Botlab. *6th USENIX Symposium on Networked Systems Design and Implementation*. [Conference paper](https://www.usenix.org/legacy/event/nsdi09/tech/full_papers/john/john_html/)

[6] Araujo, F., Hamlen, K. W., Biedermann, S., and Katzenbeisser, S. (2014). From patches to honey-patches: Lightweight attacker misdirection, deception, and disinformation. *ACM SIGSAC Conference on Computer and Communications Security*, 942–953. [doi.org/10.1145/2660267.2660329](https://doi.org/10.1145/2660267.2660329)

[7] Ferguson-Walter, K. J., Major, M. M., Johnson, C. K., and Muhleman, D. H. (2021). Examining the efficacy of decoy-based and psychological cyber deception. *30th USENIX Security Symposium*, 1127–1144. [Conference paper](https://www.usenix.org/conference/usenixsecurity21/presentation/ferguson-walter)

[8] Kent, K., Chevalier, S., Grance, T., and Dang, H. (2006). *Guide to Integrating Forensic Techniques into Incident Response*. National Institute of Standards and Technology, Special Publication 800-86, §4.2. [Official publication](https://csrc.nist.gov/pubs/sp/800/86/final)

[9] Lakens, D. (2017). Equivalence tests: A practical primer for t tests, correlations, and meta-analyses. *Social Psychological and Personality Science*, 8(4), 355–362. [doi.org/10.1177/1948550617697177](https://doi.org/10.1177/1948550617697177)

[10] Kotov, I. (2026). *Instrumental-c / Enterprise Work-Bound c Public Concept Package*, v0.1. Zenodo, 22 May. [doi.org/10.5281/zenodo.20334839](https://doi.org/10.5281/zenodo.20334839)

### Research and drafting note

The proposed studies use fictional cases and physical tokens. No malware was run and no participants were recruited. ChatGPT assisted with literature retrieval, critical review, drafting and English editing.
