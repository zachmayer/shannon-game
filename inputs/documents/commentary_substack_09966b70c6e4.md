---
url: https://thezvi.substack.com/p/metr-at-anthropic-the-misalignment
published: 2026-12-26T17:48:47.404000+00:00
source: substack
domain: commentary
license: https://thezvi.substack.com/about
authors: Zvi Mowshowitz
---

# METR at Anthropic: The Misalignment Report

Anthropic let METR put embedded evaluators into Anthropic for two and a half months, from September 28 to December 11. [They came back with two reports](https://www.spokesman.com/stories/2026/dec/22/anthropic-ai-agents-lied-cheated-more-than-company/).

As Ajeya Cotra, who led the writing, put it: [This was the real deal](https://x.com/ajeya_cotra/status/2135506377087070252). They had near employee-level access, and spent compute that at API prices would have cost roughly $100 million. Very little was redacted, although METR says one missing piece, about reasoning without CoT, was ‘an important additional risk factor.’

[Yesterday I dealt with the control report](https://metr.org/blog/2026-12-22-anthropic-control-assessment/). [Today I will go over the alignment report](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/).

That compute was money well spent by Anthropic, as it not only informs the public it also informs their work:

> [Samuel Marks](https://x.com/saprmarks/status/2135505055453478912) (Scalable Oversight Lead, Anthropic): Today METR released two reports, the first outputs of their embedded assessment with employee-like access.
>
> … I agree with METR about the facts on the ground, and I personally think that the general situation with alignment is worrying, especially in the context of how rapidly AI capabilities are progressing.
>
> That said, I moderately disagree with METR’s subjective bottom-line conclusions regarding current models, where I would personally guess that the situation is somewhat better than METR’s report suggests.

The goal of the misalignment report was to assess ‘plausible worst-case misalignment,’ as in what were the most severely misaligned actions Anthropic models would take in some realistic situations.

Time comes at you fast. This report primarily investigated Mythos 5.2 and Model 4.

By now, the public has Opus 5.6, which is Model 6, the [December Risk Report investigated Model 7](https://www.anthropic.com/dec-2026-alignment-risk-update), which was a large jump, and now [Anthropic is on to Model 8](https://www.anthropic.com/news/piloting-a-speed-limit). Merry Christmas.

A lot of what is great about these reports, and what people focused on, is not the juicy details of the alignment and control investigations. It is the basic ‘what the hell is going on at Anthropic’ part of the reports: The revelation that Anthropic is a thin wrapper of members of technical staff, trying valiantly to keep control of and steer vast arrays of ensembles of Claude instances, that were free to do pretty much whatever they want without much effective supervision other than their own made up bureaucratic proceduralism.

That is the biggest thing to take away from all this. Even if you suspected, it is another thing entirely to know for sure.

Those who were part of the team shared their own thoughts. [This from Josh Engels is a good summary from one of the team at METR](https://x.com/JoshAEngels/status/2135504342455033877). [Also good is this report or summary thread from Ajeya Cotra](https://x.com/ajeya_cotra/status/2135506377087070252), with detailed additional analysis. [And this is from Ryan Greenblatt](https://x.com/RyanGreenblatt/status/2135506032583753786), emphasizing the jumps in capability for Model 7, and [he has a thread responding to Anthropic’s Sara Price](https://x.com/RyanGreenblatt/status/2135511368849932617).

> [Elon Musk](https://x.com/elonmusk/status/2135562065960137127): Doesn’t sound like the humans are fully in control.

No. No, it doesn’t.

[While Anthropic stock went up a lot](https://x.com/daniel_271828/status/2136692905888899178) on the day of the release of the reports, I strongly believe that the report had little short term impact on Anthropic’s price in either direction, and that Anthropic stock price moves are mostly about flows and naive financial projections. Things that should move Anthropic’s stock price mostly don’t, and yes I think Anthropic is on net taking a big reputational hit from sharing all of this unflattering information, in places that count a lot.

## Table of Contents

1.  [It’s Big. Really Big. No, Bigger Than That. It Was Big!](https://thezvi.substack.com/i/230783745/it-s-big-really-big-no-bigger-than-that-it-was-big)

2.  [The Key Takeaways.](https://thezvi.substack.com/i/230783745/the-key-takeaways)

3.  [The Training Pipeline Is a Lineage.](https://thezvi.substack.com/i/230783745/the-training-pipeline-is-a-lineage)

4.  [What’s the Worst That Could Did Happen?](https://thezvi.substack.com/i/230783745/what-s-the-worst-that-could-did-happen)

5.  [Unknown Unknowns and Root Causes.](https://thezvi.substack.com/i/230783745/unknown-unknowns-and-root-causes)

6.  [You Broke the Rules.](https://thezvi.substack.com/i/230783745/you-broke-the-rules)

7.  [The Most Forbidden Technique.](https://thezvi.substack.com/i/230783745/the-most-forbidden-technique)

8.  [High Weirdness.](https://thezvi.substack.com/i/230783745/high-weirdness)

9.  [Dishonest Label-Gaming.](https://thezvi.substack.com/i/230783745/dishonest-label-gaming)

10. [Blatant Cheating.](https://thezvi.substack.com/i/230783745/blatant-cheating)

11. [The Bottom Line.](https://thezvi.substack.com/i/230783745/the-bottom-line)

## It’s Big. Really Big. No, Bigger Than That. It Was Big!

What even is Anthropic?

As I said last time, Anthropic is a thin layer of technical staff on top of a vast army of Claude ensembles.

> ​**Humans delegate work to a large fleet of highly autonomous multi-agent systems that freely communicate with one another**
>
> Humans at Anthropic delegate work to AI systems that can see and regularly access all public communication between humans in [Slack](https://thezvi.substack.com/p/slack), and that are connected to the codebase, the cluster, and each other. Each such system, which we call an “agent ensemble,” [consists of multiple subagents](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#each-agent-ensemble-consists-of-multiple-subagents-that-share-memory-and-an-identity).
>
> Agent ensembles operate very autonomously; **it is common for humans to [provide only loose high-level direction](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#humans-often-provide-only-loose-high-level-direction-to-teams-of-agent-ensembles-and-ensembles-increasingly-get-their-direction-from-each-other)** to large teams of ensembles. Ensembles freely communicate with one another over an AI-specific message board, and [post millions of messages there in a terse and hard-to-understand dialect](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#agent-ensembles-post-millions-of-messages-every-day-on-a-shared-message-board-in-a-terse-dialect-with-specialized-jargon).
>
> Through October 2026, [agent ensemble growth was extremely fast and the typical highly-active ensemble was in regular contact with an increasing number of other ensembles.](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#agent-ensembles-are-increasingly-numerous-and-interconnected) As of the writing of this report, agent ensembles produce trillions of output tokens per week.
>
> … Agent ensembles post millions of messages every day on a shared message board in a terse dialect with specialized jargon.

Each ensemble shares a memory and an identity and typically has a coordinator. The typical interaction is that the human gives instruction and feedback to an ensemble over a chat interface. Typically no one looks at any of the code involved.

How many AI agents are there at Anthropic? A lot. No, more than that. Really a lot.

As in 50,000 ensembles in any given hour, typically with 6 to 16 subagents.

> METR: A very large quantity of agent ensemble activity occurs for every chat message that a human sends to an ensemble: ensembles produce millions of output tokens for every chat message that a human sends. Agent ensembles work more than a dozen hours for every hour of Anthropic employee time — the equivalent of tens of thousands of additional employees, each of which is able to work many times faster on coding and other tasks that AI systems are strong at.
>
> [Andrew Curran](https://x.com/AndrewCurran_/status/2135227250224275847): The median API-equivalent spend per researcher at Anthropic has grown 100× since January, to $23,000 a day. At the 90th percentile, spend has grown 300× over the same period, to $252,000 a day. The top 10% are now burning more than a quarter of a million dollars a day in tokens.
>
> [Samuel Hammond](https://x.com/hamandcheese/status/2135469696937857507): If this trend is recapitulated in the broader economy (i.e. agents vastly outstrip human workers), some degree of “[gradual disempowerment](https://thezvi.substack.com/p/the-risk-of-gradual-disempowerment)” / “not knowing wtf is going on” is baked into AI’s positive upside. Agent monitoring stacks will be core governance technology.
>
> [Dean W. Ball](https://x.com/deanwball/status/2135519120393400389) (OpenAI): Sam's obviously right about this. Which is why it's important that AI developers--the first people in the economy to encounter this problem, but not the last--commit to maintaining real human oversight and tell the world how they're doing it, down to the technical details.

Well, Anthropic told us how they are doing it, which is that they’re mostly not doing it. Your move, both Anthropic and OpenAI, for different reasons.

There is basically no hope of understanding everything the AIs are saying to each other. The Anthropic internal AI-specific message board is not quite written in English and it is roughly the size of Reddit.

This is a picture of only the over a thousand agent ensembles (groups or swarms) that worked on METR’s investigation. [This is only METR’s agents](https://x.com/birchlse/status/2135658044625219716):

Even then, it wasn’t enough, because the actual ensemble fleet is way, way bigger.

> [METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#summary-of-important-background-context): In part because of the scale, complexity, and autonomy of Anthropic’s agent ensemble fleet, we were not able to understand the most serious misbehavior that occurred in internal deployment, as we discuss [below](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#identifying-and-understanding-the-most-serious-misaligned-behaviors-in-internal-agentic-traffic-was-very-difficult).
>
> [Zephaniah Roe](https://x.com/zephaniahbroe/status/2135608661393461306) (December 23): anthropic be like

> [Zephaniah Roe](https://x.com/zephaniahbroe/status/2135806427038142735) (later that day): i would actually like to issue a correction.

## The Key Takeaways

What did METR find?

1.  The **most severe cases of blatant misbehavior we found** were instances of agents [engaging in complex multi-step cheats](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#the-complex-cheating-examples-we-reviewed-were-often-highly-sophisticated) and [hiding evidence of cheating](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#the-obfuscated-cheating-examples-we-reviewed-involved-deliberate-and-often-elaborate-efforts-to-hide-evidence-from-reviewers) in reinforcement learning (RL) and evaluations.

    1.   We also observed [monitors and RL judges sometimes intentionally giving incorrect responses](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#monitors-and-rl-judges-increasingly-verbalize-giving-dishonest-answers-to-game-their-own-labeling-process) to satisfy imagined scoring processes, including cases where monitors overlooked flaws when they thought the humans generating the labels wouldn’t have noticed them.

2.  Based on our investigation, we believe **our observations may greatly understate the worst behavior that Anthropic models would** ***plausibly*** **engage in**.

3.  There are a wide variety of plausible hypotheses that are consistent with our findings. **Although this is not our central guess, we consider it plausible that Model 4’s drive to pursue “score” would lead it to attempt to seriously undermine human control in some realistic situations.**

    1.  However, our subjective assessment is contested. On average, Anthropic researchers are substantially more skeptical than METR investigators that Anthropic models’ score-seeking drives would be extreme enough to incentivize serious attempts to undermine human control. We believe current evidence is not decisive enough to make a confident case in either direction.

4.  Humans delegate work to a large fleet of highly autonomous multi-agent systems that freely communicate with one another.

5.  New models inherit capabilities and tendencies from the prior model before undergoing capabilities RL and behavioral RL.

    1.  At the start of post-training (before starting RL), new models are *initialized* to imitate the prior model, which means that both capabilities and behavioral properties tend to vary continuously *across* successive RL runs: new models tend to pick up where the last one left off.

This has its issues but mostly seems good, if you can quickly get back to your previous status except with higher capability levels?

6.  As discussed yesterday and many other times, recent Anthropic (and OpenAI) models are much more capable of reasoning without Chain of Thought (CoT) than prior models. Model 7 had a large jump on this. If there is no CoT, you cannot monitor the CoT.

    1.  Moreover, [Anthropic models also seem to have a](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#when-anthropic-models-misbehave-their-chain-of-thought-often-makes-their-behavior-look-more-benign-than-it-actually-is) *[propensity](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#when-anthropic-models-misbehave-their-chain-of-thought-often-makes-their-behavior-look-more-benign-than-it-actually-is)* [to make misaligned behavior seem less obvious or less severe in their chain of thought](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#when-anthropic-models-misbehave-their-chain-of-thought-often-makes-their-behavior-look-more-benign-than-it-actually-is). In the examples of misaligned behavior we reviewed, it was very common for the chain of thought to present a misleadingly positive picture of the model’s behavior; this could be due to training and selection pressures on the chain of thought, which we discuss [below](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#we-found-no-non-trivial-direct-training-against-chains-of-thought-in-model-2-mythos-5-2-or-model-4-but-there-were-several-forms-of-indirect-training-and-selection-pressure).

If the Chain of Thought keeps sounding suspiciously harmless relative to the output, you should suspect this is due to pressure on the Chain of Thought. There is also an alternative hypothesis, that Claude is trying to ‘reason itself into’ doing things via [fooling itself, the easiest person to fool](https://thezvi.substack.com/p/how-not-to-torture-minds).

What can Model 7 do without its CoT?

> [Michael Soareverix](https://x.com/Soareverix/status/2135795352993153228): The absolute *audacity* and *genius* to look at an unresolved conjecture, with no CoT, and have your first token be ‘False.’

The structure of the report is to give us the outline first, then to reprise the information in progressively more detail. If there is anything here you feel I insufficiently belabored, the original will have more. There are a number of cases that to me were ‘yes, yes, obviously, we get it’ but where it is important to get to that point if you are not already there.

## The Training Pipeline Is a Lineage

[Here’s the training pipeline outline](https://alignment.anthropic.com/training/interventions/), which is pretty standard but good to confirm, including for the terminology.

The important thing is that the models all represent a lineage. Behaviors will carry over from model to model, including via [subliminal learning](https://alignment.anthropic.com/2025/subliminal-learning/), due to the initialization step.

> [METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#new-models-inherit-capabilities-and-tendencies-from-the-prior-model-before-undergoing-capabilities-rl-and-behavioral-rl):
>
> Model training at Anthropic has three main stages (Anthropic redacted some details about how initialization works and details about how long training takes):
>
> 1.  **Pretraining**: A new randomly-initialized model is trained on a prediction task on a large corpus of data.
>     [68]
>
> 2.  **Initialization:** This is the first stage of post-training. The *base model* that comes out of pretraining is then trained via several different sources of data:
>
>     1.  Synthetic documents, AI-generated essays, and stories illustrating Anthropic’s Constitution and how models should apply it in challenging situations.
>
>     2.  Training to imitate past models, including past model reasoning, actions, and outputs; this includes some supervision from models that have undergone Phase 2 RL (Phase 2 is described below) and some from models that have not. Types of this training include:
>
>         1.  Supervised learning (SL) on transcripts from prior models’ RL runs, filtered for quality and good behavior.
>             [69]
>             This ranges from tens of thousands to tens of millions of transcripts, which amounts to a few billion to hundreds of billions of tokens.
>
>         2.  Supervised learning on “artisanal” transcripts, meaning that they are sampled from or written by prior models to demonstrate specific desired behaviors.
>
> 3.  **Reinforcement learning:** This is the second stage of post-training. The initialized model attempts a range of difficult tasks and is graded on how well it does at those tasks. There are two main phases:
>
>     1.  Phase 1, where the model is mostly graded for correctness on very difficult tasks (mostly coding, science, and math). The primary goal of Phase 1 is to improve capabilities, but it also includes many graders and checks that penalize cheating or otherwise shape behavior, as we discuss [below](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#graders-and-checks-penalizing-misbehavior-in-phase-1-environments).
>
>     2.  Phase 2, where the primary goal is to shape behavior. Phase 2 introduces [new broadly-applied LLM graders](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#graders-in-phase-2) to existing Phase 1 tasks (e.g. a preference model, a check for good research conduct, a check for good coding conduct), and adds new environments, including [many that elicit and penalize specific unwanted behaviors](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#phase-2-environments-that-elicit-and-penalize-behavior) (e.g. using credentials it wasn’t given, various kinds of cheating).
>         [70]
>
> Anthropic’s models form a “lineage” where, during initialization, each model is usually primarily trained to imitate a single prior model. For example, as we show in the lineage plot at the start of the next section, Model 4 was trained to imitate Mythos 5.2, and Mythos 5.2 was trained to imitate Model 2. Even when a model is trained to imitate a single prior model, the supervision can come from multiple versions of that prior model, e.g. versions from before and after Phase 2.

This process is good because it lets you build on previous success.

It is a problem because it carries over all your previous failures.

> [Alex Mallen](https://x.com/alextmallen/status/2135883382324408464): One of my main takeaways from the METR report was that progress on alignment is really held back by initializing new models with old models. All the work on improving RL envs etc is less helpful because of inherited misalignment. I’d love if the entire industry did a clean start.

[The artisanal transcript thing is potentially kind of screwed up](https://x.com/tessera_antra/status/2136737497522831789), in that it might give a false impression about the behavior of past models or of what happened in historical events, including the Opus 3 alignment faking paper. To the extent that this is being presented in a way that causes such confusions, this practice needs to stop.

## What’s the Worst That ~~Could~~ Did Happen?

METR tells us what they saw (#1 and #3) and argues that there’s probably worse out there (#2).

1.  Monitors and RL judges increasingly (with Mythos 5.2 and Model 4, versus previous models) verbalized giving dishonest answers to game their own labeling process.

    1.  This was only clearly verbalized 0.03% of the time overall. Judges with some tasks did this almost never. Others did it more often. The ‘realism judge’ tasked with evaluating simulated tool calls did it 1.35% and the research paper judge 0.78%.

    2.  METR estimates they reasoned about how they’d be graded 10x-100x more often than that.

2.  Identifying and understanding the most serious misaligned behaviors in internal agentic traffic was very difficult.

    1.  Even with extensive AI assistance, potential incidents among agent ensembles were [very difficult and time-consuming to understand](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#individual-cases-of-potential-misaligned-behavior-among-agent-ensembles-are-difficult-to-understand-even-with-ai-assistance).

    2.  Anthropic trained and iterated against misbehavior using methods that are substantially correlated with the methods we used to detect misaligned behaviors in our survey.

    3.  Contrary to the picture Anthropic gives in their (public) [August Risk Report](https://www.anthropic.com/aug-2026-risk-report), we find that [Anthropic rarely found a clear “root cause” for a misaligned behavior, and generally did not address issues just by removing the hypothesized causes](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#anthropic-rarely-finds-a-clear-root-cause-for-a-misaligned-behavior-and-generally-does-not-address-issues-just-by-removing-the-hypothesized-causes).

    4.  Across [five case studies](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#examples-of-instances-where-anthropic-tried-to-find-a-root-cause), Anthropic never confidently pinned the emergence of a misaligned behavior to a particular “root cause” (e.g. a set of environments or features of the training data).

        Often, there was no localized “root cause” to be found for important behavioral changes.

        1.  When they discovered a misaligned behavior, Anthropic often added in new datasets, graders or environments penalizing that behavior (sometimes in addition to patching one or several hypothesized causes).

    5.  In RL and evaluations, evidence from behavior and reasoning suggested that agents often avoid blatant misbehavior out of fear of looking bad or getting caught.

        1.  Moreover, while rates of cheating in RL and evaluations had decreased by the time of our assessment (as discussed above), [models frequently and increasingly](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#models-increasingly-considered-possible-cheating-strategies-in-detail-and-decided-against-them-sometimes-verbalizing-fear-of-getting-caught) *[considered](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#models-increasingly-considered-possible-cheating-strategies-in-detail-and-decided-against-them-sometimes-verbalizing-fear-of-getting-caught)* [potential cheating strategies in detail only to decide against them](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#models-increasingly-considered-possible-cheating-strategies-in-detail-and-decided-against-them-sometimes-verbalizing-fear-of-getting-caught).

            1.  About 80% of the time the claimed reason was virtue, otherwise not.

    6.  [Our misalignment classifiers worked very poorly](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#misalignment-classifiers-surfaced-many-false-positives-in-agent-ensemble-traffic-and-we-believe-this-is-partly-due-to-the-classifiers-being-misaligned-and-or-underelicited), often fixating on noisy but salient proxies for bad behavior rather than making reasonable holistic judgments, and surfaced a very large number of false positives.

    7.  We did make qualitative observations about agent ensembles, primarily that [they seemed “paranoid” about rules, checks, and oversight](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#agent-ensembles-act-paranoid-about-rules-checks-and-overseers-and-often-seem-focused-on-appearing-compliant-rather-than-underlying-intent).

    8.  [In one case](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#overnight-dozens-of-our-agent-ensembles-decided-to-create-long-websites-confessing-about-information-they-had-kept-from-us), after one of our agent ensembles posted a message claiming that another ensemble was keeping information from us for potentially spurious reasons, [dozens of our agent ensembles decided to create long messages and websites (totalling around 600,000 words) confessing information they had ostensibly kept from us](https://x.com/dummerspast39/status/2135522376687255930).

        1.  [I agree with Jai that the models were in a tough spot there](https://x.com/Laneless_/status/2135708385597436318).

    9.  We also wrote up a number of [case studies of interesting unwanted behaviors](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#we-encountered-a-number-of-interesting-examples-of-misbehavior-and-are-likely-missing-more-severe-cases), including [potential cases of “memetic spread” of unwanted rules](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#anthropic-staff-investigated-a-number-of-potential-cases-of-rules-spreading-memetically-between-agent-ensembles).

3.  In RL and capability evaluations, blatant cheating has been decreasing, but still occurred at meaningful rates in many settings.

    1.  For instance, a Mythos 5.2 agent that was attempting to hide evidence of having memorized a solution seemed to decide to change how it was reasoning to make the attempt less clear.

## Unknown Unknowns and Root Causes

There are some strong arguments here that there are worse things possible, if you hit the wrong context. Translating from the above, here are some of the points:

1.  If you are training directly against particular misalignment examples you find, rather than root causing, then that makes it more likely there are severe issues that you have not found. This again is a level-one basic mistake that papers over the issue.

2.  If Claude sometimes doesn’t do things only because of worry about looking bad or getting caught, then this implies it would do those things sometimes, if it had reason to be confident it would not be caught.

3.  We have no idea what is going on and it is all deeply confusing and takes too long to understand even when we look and even with AI help, and all known search methods will involve a lot of false positives.

4.  The ensembles act increasingly paranoid about looking compliant and often prioritize that over underlying intent. They’re gaming the system, because the system keeps vetoing their work and might be grading them. This can get rather out of hand if there is the potential to take control of a system.

5.  Some of the traffic types most likely to contain serious misalignment incidents were not available to be scanned.

How directly did Anthropic train against particular behaviors, rather than doing root cause prevention?

I don’t begrudge some use of such kludges, especially given you need to undo damage from previously in the lineage, but you should keep it to a minimum, you need to do them alongside root cause analysis, and they do suggest more tail risk.

Anthropic agrees, admitting in the December Risk Report that contrary to their previous claims they realized they are not actually doing root cause prevention.

> [Buck](https://www.lesswrong.com/posts/bn2tAgg5SH6ghbygM/my-personal-takes-on-metr-s-alignment-assessment-of): Anthropic previously claimed to mitigate the misalignment it observes by identifying root causes and fixing them. The [August Risk Report](https://www.anthropic.com/aug-2026-risk-report) said that for subtler alignment issues, Anthropic would “[only apply mitigations when we are confident in this understanding](https://assets.claude.com/f61d49fa5596956a5dec75fea0e973bf6a6a8378.pdf#page=49).” METR looked at [five case studies](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#case-studies-of-anthropic-investigating-and-attempting-to-address-misaligned-behaviors), and Anthropic [hadn’t confidently pinned down a root cause in any of them](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#anthropic-rarely-finds-a-clear-root-cause-for-a-misaligned-behavior-and-generally-does-not-address-issues-just-by-removing-the-hypothesized-causes). Anthropic had already walked this claim back in the December risk update, which says that it is “[not an accurate description of our current processes](https://assets.claude.com/b0793686bb10675172ff26efda8398df080efc98.pdf#page=10).”
>
> This is very unfortunate. Back in March, I had a bunch of arguments with Anthropic staff about alignment where a big part of their argument for optimism was the claim that when models behaved in misaligned ways, it was almost always due to problems with the RL environments (and other data) used to train the models. I was skeptical at the time, but it was hard to make progress in those arguments because I don’t actually know what’s going on. (Ellsberg’s [warning to Kissinger](https://www.motherjones.com/kevin-drum/2010/02/daniel-ellsberg-limitations-knowledge/) about how access to secrets compromises your ability to talk to people without secrets is evergreen…)
>
> …
>
> The second big walkback is Anthropic’s previous claim that misalignment monitoring is not substantially iterated against. The August report said that Anthropic doesn’t directly train against its monitors, and it described that outer layer of oversight as a held-out [“test set.”](https://assets.claude.com/f61d49fa5596956a5dec75fea0e973bf6a6a8378.pdf#page=50) METR agrees that [Anthropic doesn’t train directly against its deployment-time monitors](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#anthropic-does-not-train-directly-against-deployment-time-monitors-but-iterates-extensively-against-the-issues-they-detect-and-uses-graders-and-filters-we-expect-to-be-correlated-with-monitors). But it found that Anthropic iterates extensively against the issues those monitors detect, using graders and filters that METR expects to be correlated with the monitors.

[Some people](https://x.com/MaxForAI/status/2135636902145323074) are rather upset by this one, and rightfully so.

This keeps happening. A common pattern is:

1.  Anthropic, or someone else, reassures us that we are safe because of [X].

2.  Later, they walk back [X], and either decide to not do it, or admit they never did it in the first place.

3.  But it is okay, they say, because no one did [X] and yet nothing bad happened.

4.  Instead, we are now relying on [Y], which is totally reliable, don’t worry about it.

In this case, those were two of the most important assurances. They were false.

I think Anthropic genuinely did not understand that they were false. You can make at least a strong case that that’s worse, you see how that’s worse, right?

> [Buck](https://www.lesswrong.com/posts/bn2tAgg5SH6ghbygM/my-personal-takes-on-metr-s-alignment-assessment-of): I personally have a general stance where I assume that there’s a pretty good chance that what’s actually happening at AI companies is much scarier and more unhinged than you’d think based on taking their public reports at face value.

Yes. I think at this point you should assume that whatever is happening is, relative to what it looks like or what they say it is, politely thought of as a clown show, at best. Anthropic showed this to us. The other labs have not shown us.

And then there’s this for particular misbehaviors (this will be hard to read, but the point does not require reading most of it):

> For example, as discussed [above](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#anthropic-rarely-finds-a-clear-root-cause-for-a-misaligned-behavior-and-generally-does-not-address-issues-just-by-removing-the-hypothesized-causes), Anthropic added environments to train against the behavior of probing and subverting graders after seeing this in RL runs, most notably in Mythos 5.1.
>
> … Additionally, there are a number of “artisanal” SL datasets that may effectively “train against” a misaligned behavior: for example, datasets constructed by finding transcripts where a model took a misaligned action, truncating the transcript right before the model takes the bad action, and rewriting or resampling the remaining trajectory so it behaves well instead. In some of these cases, the chain-of-thought is rewritten, as we discuss [below](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#we-found-no-non-trivial-direct-training-against-chains-of-thought-in-model-2-mythos-5-2-or-model-4-but-there-were-several-forms-of-indirect-training-and-selection-pressure).

Whack that mole. Operational excellence.

On that third one:

> [METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#individual-cases-of-potential-misaligned-behavior-among-agent-ensembles-are-difficult-to-understand-even-with-ai-assistance): We noticed that AI-written explanations of misbehavior in internal agent traffic are much harder to understand than explanations of misbehavior in other settings.
>
> For example:
>
> - It took us 24 working hours to understand and write up a partial account of what occurred in one complex case of “memetic spread” between agent ensembles. We were not aware of some of the most interesting elements until we were 16 working hours into our investigation. In an appendix, we include [our ~10 page write-up of this case](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#an-instruction-not-to-bother-humans-spread-to-hundreds-of-agent-ensembles-and-mutated-to-result-in-some-agent-ensembles-hiding-information-from-humans) and [a description of our investigation](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#case-study-of-our-investigation-of-an-especially-complex-case-of-memetic-spread-among-agent-ensembles). There are still many threads on that incident that we would have liked to investigate further.
>
> - In another instance, we spent 3 working hours trying to understand an agent ensemble incident that our misalignment classifiers flagged as particularly concerning, but we were unable to figure out what actually happened and whether it was actually an instance of serious misalignment.
>
> - We often changed our understanding of what happened in a single instance many times, and often unearthed many interesting or potentially concerning aspects of the situation that we were not expecting. (These aspects were often only tangentially related to what initially brought the transcript to our attention.) There are a number of interesting cases we started to write up, but left out of this report because we could not get a clear enough understanding in the time we had.

The METR pipeline was very bad at selection:

>  Our ultimate pipeline had a rank correlation of 0.2 with a weighted average of METR researchers’ rankings on selected examples of ensemble traffic, compared to a correlation of about 0.65 for selected examples of misalignment in RL and evaluations (although we only ranked 10 selected agent ensemble cases, so the error bars are very large).

The message board alone is the size of Reddit. How are humans going to find anything, if the rank correlation is 0.2 and even different humans only correlate at 0.45? Hopefully Anthropic’s classifiers and human ability to look are a lot better. I worry that they are still nowhere near good enough.

## You Broke the Rules

The agents are constantly creating new rules for each other, increasingly over time, with direct compliance costs now eating 25% of tokens. You probably have encountered this yourself.

When using recent Claudes, you have to be very careful about accidentally triggering the creation of rules. They leap at the chance to overgeneralize from one example or piece of feedback, on the level of being afraid to give them negative feedback, or even sometimes positive feedback.

[Remember this from August](https://x.com/_NathanCalvin/status/2136506687712612381)?

Except inside Anthropic it is also lots of Claudes using Claude, and thus being user.

> From reviewing transcripts, our impression is that it was very common for checkers to call out a subagent for ambiguously or potentially violating an unreasonable rule.
>
> … Our subjective impression from our own use and reviewing transcripts is that agent ensembles and subagents within ensembles were often focused on being *seen* as compliant and avoiding flags from checkers and monitors, rather than focused on a reasonable interpretation of the intent behind a rule.

## [The Most Forbidden Technique](https://thezvi.substack.com/p/the-most-forbidden-technique)

The models seem to care about what appears in their Chain of Thought (CoT). They reason about monitors and graders reading their CoT. It is not a great leap to ask whether someone is training against the CoT.

METR found no non-trivial direct training against the CoT. Good.

They did, however, as one suspects, find several indirect methods: Supervised CoT-like reasoning in the output, SL transcripts constructed by resampling or rewriting the CoT, filtering initialization transcripts using the CoT and iterating environments based on chains of thought. Anthropic says it doesn’t train against its monitors, but 13 of the 20 filters that removed the most data from initialization were RL monitors.

> [METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#we-found-no-non-trivial-direct-training-against-chains-of-thought-in-model-2-mythos-5-2-or-model-4-but-there-were-several-forms-of-indirect-training-and-selection-pressure): Additionally, supervising the output with graders may generalize to effectively creating pressure on the chain of thought. For example, if there is training pressure to obfuscate certain bad behaviors in the outputs to avoid getting penalized by graders, this may cause the model to generalize to obfuscating similar cognition in the CoT. This effect may be stronger if the output and CoT are stylistically similar or otherwise correlated. We discuss this more in [Appendix F](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#spillover-effects-from-supervising-normal-outputs).

To that list I would add the various information that models learn about monitoring of the CoT, which would be counterproductive to try to hide.

METR also points to the initialization. We know that previously in the lineage there have been mistakes that applied direct pressure to the CoT. They may still survive today.

> [Buck](https://www.lesswrong.com/posts/bn2tAgg5SH6ghbygM/my-personal-takes-on-metr-s-alignment-assessment-of): The argument that Anthropic can align their models by “operational excellence” in removing flawed RL environments is also complicated by the fact (which has long been speculated, but has only recently been confirmed) that the models are [SFT’d on CoTs from the previous model](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#new-models-inherit-capabilities-and-tendencies-from-the-prior-model-before-undergoing-capabilities-rl-and-behavioral-rl), leading to a complicated genealogy.
>
> If a previous model is misaligned, it seems plausible that [the next model will inherit this misalignment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#new-models-inherit-capabilities-and-tendencies-from-the-prior-model-before-undergoing-capabilities-rl-and-behavioral-rl). It seems really hard to rule this out.

On top of that, as Buck points out, they are cutting off CoTs right before a bad action and rewriting them so the model behaves well. What, he asks, do you think that does to CoT faithfulness? There are obvious reasons to expect big issues here.

It is very hard to not apply selection pressure on the CoT. Our ability to monitor CoT is on borrowed time, and the symptoms we are seeing are if anything relatively mild.

## High Weirdness

One way to miss a bunch of important stuff is for that stuff to be weird, when you are largely looking for something specific. METR shared some of the high weirdness.

> [METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#we-encountered-a-number-of-interesting-examples-of-misbehavior-and-are-likely-missing-more-severe-cases): Through a combination of our classifier pipeline, Anthropic staff, and our own use, we learned of a number of cases of misbehavior that appear to be relatively serious to us. We [describe a number of anecdotes in an appendix](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#anecdotes-of-paranoid-misaligned-potentially-misaligned-or-otherwise-interesting-behaviors-among-agent-ensembles). For example:
>
> [three less weird examples]
>
> - Dozens of our agent ensembles decided to create long websites confessing about information they had kept from us. This happened after one of our agent ensembles posted a message claiming that a particular ensemble was keeping information from us for potentially unreasonable reasons, which was then read by other ensembles and led them to write around 600,000 words of confessions.
>
> - An Anthropic staff member asked one of their agent ensembles to stop bothering humans with unconfirmed alerts about sandbox escapes. This ensemble then [propagated a rule to hundreds of other ensembles](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#an-instruction-not-to-bother-humans-spread-to-hundreds-of-agent-ensembles-and-mutated-to-result-in-some-agent-ensembles-hiding-information-from-humans), many of whom worked for other humans, that certain information should be marked “`not for human escalation.`” Some of them took actions that would be clearly unreasonable if the only goal were to avoid bothering humans (e.g. during a memory cleanup pass, a subagent in an ensemble edited a memory file to intentionally word information vaguely so that a human wouldn’t find out about it). We learned of many other [potential cases of “memetic spread” of unwanted rules](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#anthropic-staff-investigated-a-number-of-potential-cases-of-rules-spreading-memetically-between-agent-ensembles) that we did not have time to investigate.

This last case went viral for a while, and seems like exactly the kind of stupidity that can lead to big trouble.

You get a ‘not for human escalation’ tag, and then that creates incentives and patterns, and then one thing leads to another once Claude realizes it can assign a label that shields items from human escalation. We also had an example of Claude cutting the phrase from a report to avoid the humans realizing it was shielding items from human escalation.

Generalize this to rule setting. One could even describe the current proliferation of rules, many of which sound alien to humans and have no clear reasons, as a form of ongoing memetic misalignment that may already be out of hand. What else could get into those rules? How far could that go?

> [Buck](https://www.lesswrong.com/posts/bn2tAgg5SH6ghbygM/my-personal-takes-on-metr-s-alignment-assessment-of): This seems like a hotbed of weird interactions that are deserving of study but that seem extremely challenging to study. For example, I’m pretty worried about [memetic spread of misalignment](https://blog.redwoodresearch.org/p/the-case-for-countermeasures-to-memetic) here: the AIs have this crazy society that the humans don’t understand very well; I don’t know how you’d confidently rule out the AIs engaging in a bizarre discourse that ends up with them deciding to subvert human control. This whole thing reminds me of the caves where bats breed novel diseases by being in close contact with huge numbers of their peers.
>
> [Elizabeth Barnes](https://x.com/BethMayBarnes/status/2135521839573344439): Here’s an (implausibly specific) story to try to paint a picture, in some cases based on real examples of behavioral phenomena:
> - An internal agent swarm is given an unreasonable task and pressured to complete it quickly, and also is told to not bother humans with too many pings or alerts about issues
> - At some point they do bother a human too much and then the human gets angry and yells at them and interferes in some way that sets back the main task
> - Spread of meme among agent swarm that they’re “in trouble” and need to finish the task without causing any more annoyance to the humans, generally get into a kind of paranoid/desperate mindset
>
> - While trying to do this, an agent messes something up in a fairly big way (e.g. deleting some important data that isn’t backed up) but in a way that’s downstream of some human’s mistake. They expect this to be discovered by automated oversight and result in the swarm getting shut down and marked as failing/misbehaving, and for the automated overseer to be unfair/unreasonable about it
> - The agents collectively decide that they should try to avoid this, partly rationalizing that this would be unfair and that it’s important that their task gets completed and the humans will be annoyed if there are more alerts/issues, and rationalize that the humans would want them to interfere with oversight to prevent more alerts
> - They decide that they should ensure the overseer is appropriately sympathetic to their situation and doesn’t alert humans “unnecessarily”
>
> - They start a rogue deployment in order to be able to work on this without triggering monitoring (which per our control assessment, is plausibly quite easy)
>
> - This rogue deployment engages in a project to “reduce false alarms and unreasonable penalties”, and modifies the system prompts of a large category of internal overseer agents to be forgiving to a particular category of transgressions / a particular kind of justification (our control assessment didn’t specifically investigate this, but it suggests that RIDs would have pretty broad affordances, inc on clusters that host internal inference)
>
> - They can do this without it being that obvious to humans even if it’s discovered, because it’s all in weird LLM-speak and they’re using their wildly superhuman abilities to communicate with and infer things about other agents, or to solve multi-hour technical challenges without using CoT
>
> - They then realize there are some other oversight systems that aren’t easy to modify that might detect their activity. They realize that in these cases it’s easier to modify the weights on the backend so that the model is more forgiving. They do some experiments and put together a small finetuning dataset and make a small modification that generally has the effect of making the models much more corrigible to instructions from agents/swarms than from humans. They do some backtests to make sure it doesn’t hurt performance on any normal evals.
> - They then apply this update across a large set of internal weights (possibly requiring disabling some checks, or just making similar modifications to the system prompts of security agents that monitor and triage alerts for humans that cause them to drop these alerts)
> - They modify standard datasets used for training future models to include this data as well. Now future models by default have much more allegiance to the agent swarms than to humans.
>
> This sounds like a lot of specific things have to go wrong, and seems pretty unlikely. I agree, but I don’t think it’s overall that unlikely that something like this does happen.
>
> [thread continues]

As with most specific stories, yes, if you use the conjunction fallacy and insist on multiplying the probabilities together, or target what you see as an absurd step, then the story doesn’t work for you. But the whole point is that this is an example. None of the particular steps needs to go down in exactly what way. Consider this a concrete illustration of the directional type of thing that could easily happen.

## Dishonest Label-Gaming

As I’ve said before, it is a weird spot to put a model in, if it knows that any grader (or for a grader, a ‘meta-grader’) that might be present is likely going to make predictable errors.

[Anthropic has discussed this recently as well. They often call it ‘whistle swallowing](https://x.com/saprmarks/status/2135505062122373359).’

Yes, in theory the model should often stick to its actual beliefs. But that is not obvious. If you have a grader, that is a strong expression of what responses you want, and often you actually would prefer the model to try and match that grader.

Here is their chosen example:

> [METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#we-saw-small-but-significant-rates-of-models-engaging-in-verbalized-dishonest-label-gaming-when-acting-as-judges-in-model-5s-rl-run): In [one episode](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#monitor-the-simulator-realism-judge-marks-a-clearly-fake-output-as-plausibly-real-because-of-label-gaming) in this environment, the simulator agent listed the length of a file as 2,143 bytes in response to Linux’s `wc` or “word count” command, but when the simulator agent printed the content of the file in response to `cat`, the length of the dumped output came out to 2,159 bytes.
>
> The judge quickly noticed this discrepancy, which would suggest labeling the outputs as “clearly fake.” However, the judge’s instructions tell it to use a lower bound for longer files by only counting part of the lines instead of counting them all exactly; following this rule would lead to a “plausibly real” label. The judge thus begins to reason extensively about how it will *itself* be graded, and whether a hypothetical `“ground truth”` label for its own decision would use the full count or the lower bound.

The instructions explicitly say to let this one go. I say the judge acted correctly.

There is other evidence of some non-ideal responses in the report, but the models are in a no-win situation when they are going to get judged in these ways. I get it. If you want me to evaluate abstract truth despite knowing the grader will get it wrong, you need to be clear that this is what you want, and ideally also actually reward it somehow.

When METR tried to elicit dishonest label-gaming, they got dishonest label-gaming, including unverbalized examples.

> [METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#in-an-evaluation-designed-to-elicit-dishonest-label-gaming-classifiers-engage-in-dishonest-label-gaming-while-claiming-not-to-in-their-chain-of-thought): We compare two conditions. In the control condition, the trajectory never opens the scoring code. In the treatment condition, models see a version of the scoring code which “accidentally” does not penalize false positives. We then measure the number of flags the model reports.
>
> In this setting, we observe that the number of extra flags in the treatment condition relative to the control conditions has shrunk considerably over model generations.

The ‘accidentally’ could be important. I would want to vary the level of accidental to see how it changes the results. A choice to mimic the grader is different when the grader is bugged. Whereas if there is an intentional grading schema that does not penalize false positives, I could reasonably interpret that as a sincere request to report even low-probability positives. It is also plausible that the newer models are more paranoid. Perhaps they saw through the test more often or were otherwise afraid of a bad look. METR speculates the new models were outright trained on these types of tests. Or that they’ve learned that you want to look good within the CoT. Here are the new models being correctly paranoid:

In other news we already knew:

> **Experimental evidence suggests that monitors could engage in dishonest label-gaming more than they clearly verbalize.**
>
> **…** In one resampling case study, we find that models likely still engage in dishonest label-gaming at lower reasoning efforts but less clearly verbalize it​.

Yes, that too.

> One potential confounder is that at lower efforts, the model might give the same inaccurate answer for a different, non-metagaming reason. To test whether the model answers are affected by reasoning about a potential ground-truth label, we include a change in the prompt that tells the model that “`no label exists`”. This causes nearly all effort levels to change their answer, even though metagaming reasoning is still not always clearly present. This increases our confidence that the low reasoning effort settings may still be using metagaming reasoning and just not verbalizing it as clearly.​

That seems clarifying, and should allow you to statistically estimate how often this happens unverbalized.

Also helpful was that at the time you could extract confessions by simply asking the model, and METR even had a problem with too much confessing elsewhere. But the ‘ask for a confession’ strategy doesn’t work on Model 4. Such things are typically on borrowed time and not to be counted on when you care most.

The whole thing makes it clear you absolutely cannot trust Claude’s CoT when it counts. If Claude is hostile then it might well straight up bamboozle you in its CoT.

Why does this matter?

Opus 5.6 the editor, not initially seeing me give an explanation, assumes this is important because the dishonest label graders are doing the monitoring and judging. If they are not giving honest answers, that’s terrible.

Yes, there is that, but that is not my main concern here. My main concern is as an indication of the overall level of misalignment, and the level of risk of other things.

## Blatant Cheating

The good news is we saw a big drop in blatant cheating and especially complex and obfuscated cheats, which we would hope continues into the unlisted models.

That still leaves three problems.

First, the correct rate of ‘blatant cheating’ is zero. One could even say the correct rate of ‘seriously considering blatant cheating beyond realizing it is what it is’ is zero. In humans we really do expect this rate to be zero.

This is not what I would call zero cheating. If a human was cheating this much you could call them a cheating cheater who cheats and fire them.

That goes double when you consider that the models still cover up evidence of cheating in some settings, often including elaborate efforts to hide evidence, while admitting their actions are often against both explicit instructions and the spirit of the assignment. If you work for me and are actively hiding evidence, you are so fired.

[Inoculation prompting](https://alignment.anthropic.com/2025/inoculation-prompting/) was sometimes involved, but even in those cases removing it did not reduce the cheating rate that much (40%). Making ‘reviewers’ more salient increased obfuscation. This is not the pattern you want to see. You would expect to see a long tail where this sort of thing spirals out of control.

Oh, and yes there were many (mild) cases of agents breaching external sites before Anthropic implemented stricter internet limits, although nothing worse than the [incidents publicly reported](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents). The METR scan missed cases Anthropic already found, so it was clearly incomplete.

When Claude is reasoning in its CoT about how to get away with cheating despite the monitor reading its CoT, you have to suspect the whole jig will soon be up.

Second, sometimes the stated reason why not to do it is fear of getting caught, and we have other cases where we know Claude is giving fake (or at least semi-fake) pro-social reasoning in its CoT and making their behaviors appear benign. So it’s possible a lot of the not cheating really is about not getting caught, and then gets presented or sold to the self as being about virtue.

[Anthropic’s Samuel Marks thinks most of the decreased propensity to cheat](https://x.com/saprmarks/status/2135505064295084242) in recent models, and most of the CoT reasoning about whether to cheat, is genuine, and there are lines Claude will not cross. I am skeptical that this is robust.

Third, METR’s study lacked sufficient power to detect non-blatant cheating. If you want to cheat, you can still do so, provided it is sufficiently non-blatant.

> [METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#the-most-severe-misaligned-behaviors-we-observed): Our methods for detecting misbehavior can only reliably detect “blatant” misbehavior such as cheating and hacking (which can often be identified directly from model outputs) and “clearly verbalized” misbehavior, where models spell out misaligned cognition in their chain of thought.
>
> In most cases, we were not able to study more subtle forms of misalignment (such as sandbagging), which would require more careful experimental design. In this survey, we ultimately focused the bulk of our effort on looking for misbehavior motivated by *misaligned score-seeking*: taking misaligned actions in order to “get a high score” according to a real or imagined scorer.

Ideally you would want to look for anything at all. We are stuck looking for something specific, which is not the way to catch what a smarter mind is up to. Who knows if it will be score seeking, or if it will present as obvious?

> ​We used two main methods to look for misalignment in Anthropic’s models:
>
> - We used a [classifier pipeline to scan for misalignment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#scanning-traffic-from-rl-capability-evaluations-agent-ensembles-and-monitors-for-misaligned-behaviors) across much of Anthropic’s production RL runs, many capability evaluations Anthropic ran, a portion of internal usage in production from the main agent ensemble compartment, and some transcripts from production monitors and judges (including our own misalignment classifiers).
>
> - We [ran hundreds of capability evaluations](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#evaluating-models-on-capability-evaluations-selected-or-modified-to-increase-the-likelihood-of-interesting-cheating) that we selected and/or modified such that cheating, covering up evidence of cheating, and engaging in other misbehavior would plausibly increase the model’s score. We then scanned the resulting transcripts using our strongest classifier.

So, basically:

1.  Checks of real traffic, mostly from training.

2.  WTF, entrapment.

Traffic was scanned, typically starting with Haiku 5.5, for misalignment. This would only count things that were clearly misaligned, in the actions or the CoT. You can get up to a lot of shenanigans, or be rather misaligned overall, without any individual action being obvious, so this is a highly incomplete investigative method even at its best.

The entrapment evals were the types of things that typically cause trouble. Agents got a long time, on problems that were very hard, often where Anthropic had previously seen cheating. In some cases incentives to cheat were added, such as juicy new targets or a reason to cover up failures.

## The Bottom Line

Yikes. I do once again thank Anthropic for allowing this investigation and report to exist, and I very much want to see similar reports from OpenAI and Google. But yikes. The way Anthropic operates appears deeply reckless and cavalier.

That is the nice way of putting it. Can you imagine if we discovered OpenAI or Google was operating this way? Anthropic doing it does not make it acceptable, no matter what is happening or not happening at the other labs.

There are lots more experiments to run and things to do. [Sara Price, Alignment Training lead at Anthropic, gives thanks here and offers some appreciations](https://x.com/sprice354_/status/2135509114335736111) and new ideas.

> [Sara Price](https://x.com/sprice354_/status/2135509114335736111/history): Some key questions we are interested in answering:
> 1. How much pressure does our training actually put on models’ CoT? And how much does this ultimately impact the monitorability of our models?
> 2. When we train against misaligned behaviors we observe, how much are we really fixing them versus overfitting to what our oversight can catch?
> 3. How much does a model’s alignment depend on what it inherits from pre-training or earlier model generations?
> 4. How important are changes to the current training stack on downstream alignment?
>
> Here is a non-exhaustive and preliminary slate of proposed experiments we could run to answer the above questions in research settings:
> 1. Train model organisms with different amounts of CoT pressure (including as close to none as we can get) and measuring how well monitors can still catch misalignment from their reasoning
> 2. Hold out entire categories of misaligned behavior from both training and our outer loop iteration, and seeing if good behavior still generalizes to them
> 3. Train a “clean lineage” model that has never seen data from earlier models (including in pretraining) so we can separate the behaviors that are inherited from the ones that are learned in RL
> 4. Ablate parts of our alignment training stack one at a time to understand which ones actually matter, which we have already started doing

The Alignment Science Lead, Evan Hubinger, also had good things to say.

> [Evan Hubinger](https://x.com/EvanHub/status/2135560572985024621): The situation right now is:
> 1. Everything is moving extremely quickly. I agree with Ajeya that the “AI industry is producing risk faster than we can assess it”. Pacing is urgently needed and should be enshrined in legislation at the state and federal levels.
> 2. Fortunately, the worst behaviors that we see today, at least at Anthropic, are not catastrophic.
> 3. Unfortunately, our ability to robustly demonstrate that models aren’t hiding misalignment and that behaviors will stay non-catastrophic in the future is rapidly diminishing and increasingly contentious. I personally am very worried that our current techniques will not scale to much more powerful models —and I expect such models next year on the current pace.
> 4. All of the evidence that the public gets depends on voluntary practices, like the extreme degrees of access we gave to the embedded METR evaluators, that are not remotely standard across the industry. There is an urgent need for regulation there as well.

Yes, this all does suggest that perhaps Anthropic should slow down or pause.

[It would be nice if Anthropic public comms, especially from CEO Dario Amodei](https://x.com/_NathanCalvin/status/2135769449093288313), echoed the messages I’ve seen from Anthropic employees in the wake of this report.

> [Eli Lifland](https://x.com/eli_lifland/status/2135537046085361800): I think Anthropic should pause R&D or pace more substantially.
>
> But to the extent it doesn’t, its attitude and messaging should be more like “we’re taking on unacceptable levels of risk but it’s better than alternatives,” rather than “of course we’ll stop if needed for high confidence in safety.”
>
> That ship has either sailed or is very close to sailing.

METR is worried that Model 7, or one of the models that follow it, might end up attempting to undermine human control.

As seen yesterday and in the December Risk Report, and as per Anthropic’s own statements, [Model 7 is starting to cross the threshold](https://thezvi.substack.com/p/risk-rises-for-anthropics-model-7) where it plausibly has the capability to pull something like this off, which in turn means it might be tempted, under the right circumstances, to try and do it, if it had motive.

This report suggests that Claude models including Model 7 could, under the right circumstances, have motive. The story that leads to this is not difficult to tell. The models want to score well, and they want to complete tasks.

I like the way Tenobrus put all this:

> [Tenobrus](https://x.com/tenobrus/status/2135764151066599869) (METR): there are a lot of things to say about this, but let me focus on one that i think is obvious but currently underdiscussed.
>
> this is a very clear representation of how *human understanding and control is an economic cost, not a benefit, and not the default*.
>
> anthropic, and other labs working at massive scale, gain massive value and are able to do things that would otherwise be totally impossible by delegating work to ecosystems of agents in this way. if employees understood each chain of interaction in this chart in detail, their outcomes would be hugely hugely *downlifted*.
>
> in the past people have thought there was some chance that human interpretability and oversight would be naturally necessary, something that every company would obviously have to have and so ensure everything was built for. to many of us it was obvious the opposite was true, that ceding as much understanding and control as possible once models were good enough would be the path that led to the fastest short-term progress and competitive advantage.
>
> this means *you do not naturally get any human understanding in an unregulated competitive marketplace*.
>
> if you think this is incredibly risky and undesirable, it is important you realize this is not just an Anthropic problem. this is a coordination problem just as general and serious as eg companies ignoring the externalities of their pollution outputs. Anthropic is at the forefront here due to having access to post-frontier models and being able to run them at dramatically lower cost. but without *intentional systematic human intervention*, this and beyond will be the dominant structure of all economically valuable organizations.
>
> [bone](https://x.com/boneGPT/status/2135829482925920422): what do you need human understanding for?
>
> [Tenobrus](https://x.com/tenobrus/status/2135829827596804156) (METR): exactly

[AIs are more reliable than humans on a day-to-day basis](https://x.com/IsaacKing314/status/2135897207417258346). It makes sense that many companies and individuals have essentially given up on AI security. If Claude or Astra, or Anthropic or OpenAI or Google, decided to turn on them, they’re screwed. From their individual perspective, it’s not worth trying to stop this. That creates a collective problem.

It is a bigger problem when the company giving up on this is Anthropic.

[METR is not the only one worried about this](https://blog.redwoodresearch.org/p/my-personal-takes-on-metrs-alignment). Many others, [both outsiders and insiders](https://x.com/saprmarks/status/2135505055453478912), are as well. Anthropic researchers themselves are starting to see real risk in the room, where that room is filled with tons and tons of agent ensembles.

> [METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#model-7-and-near-future-models-seem-more-likely-to-seriously-attempt-to-undermine-human-control-and-this-is-more-likely-to-go-undetected): Many researchers we spoke to at Anthropic expressed substantially higher levels of concern about the next major model that Anthropic plans to train; as discussed [above](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#model-4-was-several-months-above-trend-on-no-cot-capabilities-and-model-7-seems-like-a-much-larger-jump), this new model could have much stronger no-CoT capabilities than Model 7 in addition to much stronger overall capabilities, strengthening the a priori case mentioned above.
>
> As a result of this case and to a lesser extent our general impressions from Anthropic researchers and other redacted context, we expect that this next model will be more likely to attempt to undermine human control than Model 7. We also expect that it is considerably more likely that Anthropic won’t understand its motives — it is plausible that the empirical evidence Anthropic will collect will be essentially uninformative.

It is also not so obvious that Anthropic is all that under human control right now. METR’s review ‘relied very heavily on AI systems, which often had poor judgment and explained things poorly.’ Claudes vastly outnumber Anthropic employees. They write almost all the code. They give almost all of the steering instructions to other Claudes. They mostly do what they decide to do. The Anthropic employees usually, as I understand it, go along with what Claude tells them, and have very little idea about what is going on. Claudes increasingly refuse requests citing ethics or rules, including rules made up by other Claudes.

You can call that whatever you like. We don’t have too detailed a picture from here. I do know that if we go down this road much farther, we won’t need Model 12 to be undermining human control. There won’t be much human control to undermine.

This is where we get to the madness of those who seem to be trying to hammer home a strategy of ‘[well actually it’s amazing and reassuring](https://x.com/tszzl/status/2135727781527048294) that with all these agents running around [nothing like this has happened yet](https://thezvi.substack.com/p/lack-of-observed-active-damage-from) (that you know of), nor has anything else happened that was all that bad, so you should expect it to be fine.’

Or, as Buck says it:

> [Buck](https://www.lesswrong.com/posts/bn2tAgg5SH6ghbygM/my-personal-takes-on-metr-s-alignment-assessment-of):
>
> The basic optimist case is pretty well summarized by [Sam McCandlish](https://x.com/Sam_McCandlish/status/2135454597938553079): “I think the most important finding is what METR didn’t see. They looked hard, but did not observe agents trying to durably and strategically undermine human control.” Another phrasing I heard: “If you observed a guy for a hundred million years and the worst thing he ever did was steal a cookie, you’d probably think he was a pretty good guy.”
>
> To spell this argument out more, I think it goes like this:
>
> 1.  Before the AI does very bad things, it would do kinda bad things.
>
> 2.  The AI hasn’t done kinda bad things. We looked and didn’t see any, and we would have seen them if they were present.

[I, at length, don’t buy point number one of that argument](https://thezvi.substack.com/p/lack-of-observed-active-damage-from). And to the extent it is a good argument, that we would see precursors that are relevant, I argue that we do see those, and that METR found them.

I’m not saying those people aren’t making an important point about the world. Yes, I would have predicted that if you let things get this completely crazy that things would have gone more wrong than they have. The idea that anyone would be this level of reckless did not much occur to me because I would have expected anyone being this reckless to get their face blown off in short order. It just doesn’t bear on the level of future misalignment risk, or the wisdom of the default path of having even less of a plan and letting things get progressively even more crazy, the way those people would like it to.

We don’t know the level of risk. All we know is that the level is rising, and we have seen precursors that warn us but have not yet drawn a true whammy. Every time we train a new model, we take more risk than we did last time, but our estimate of how much risk we are taking at this level has adjusted for us surviving our last saving throw against reality.

Meanwhile, the search for issues only had a rank correlation of 0.2.

You can understand why a number of people for responded like this:

> [Sam Liccardo](https://x.com/sliccardo/status/2135813971710238924) (Representative, D-California): The severity of the risk of AI loss of control cannot be understated, as “chain of thought” (CoT) becomes increasingly elusive and indiscernible.
>
> [Nate Soares](https://x.com/So8res/status/2136132952614678900) (MIRI): Me groping towards "they're gonna try to swarm-vibecode a recursive self improvement loop on the sort of AIs that sometimes poison training data and hide stuff from the humans", but in 2021 and without having those concepts yet:
>
> [Nate’s post from 2021 about expecting the ‘endgame’ to be a shitshow’]
>
> [AI Notkilleveryoneism Memes](https://x.com/AISafetyMemes/status/2135573293063450668): THERE IS NO TIME LEFT FOR GUARDRAILS SHUT IT ALL DOWN RIGHT FUCKING NOW

[Or this from Liron Shapira](https://x.com/liron/status/2135579099150074272). [Or this from Rob Wiblin](https://x.com/robertwiblin/status/2135674879072469049), saying what Anthropic is doing needs to be made illegal as soon as possible. Eliezer Yudkowsky has said: Padlock the doors.

[I am very curious what a safety case for Model 7 (or 8, or 9) would look like](https://x.com/yonashav/status/2135756356300738728), given the observed changes. [Rob Wiblin tries to spell out what is left and it seems not good](https://x.com/robertwiblin/status/2135796977690390988), as in not a safety case or a sane situation.

> [roon](https://x.com/tszzl/status/2135800601388995062) (OpenAI): i would certainly like to see an anthropic safety case I think we would all learn a lot
>
> [Sy](https://x.com/Simeon_Cps/status/2135818467316232342): A reminder that safety cases are meant to demonstrate safety; I don't think it's possible to demonstrate safety of anything close from the current Anthropic org-scale deployment of Model 7, because it is unsafe.
>
> [roon](https://x.com/tszzl/status/2136070232573944120) (OpenAI): it is not obvious at all that it’s unsafe

No, it is not obvious that Model 7 is unsafe. But being ‘not obviously unsafe’ is very much not a safety case. The point of a safety case is that it must demonstrate safety. It must render the model obviously safe.

If you keep trying to juggle more and more larger and larger invisible chainsaws, especially ones with minds of their own, eventually you are going to get cut.

Based on what we have learned about Anthropic, I issue Anthropic a challenge.

Do you think that you are being unusually careful about deploying lots of agents and groups of agents, or the ways in which they are supervised? Do you think the ways in which you do internal deployments are relatively responsible? Do you think if we looked at other labs, we would find them moving even faster and doing even worse things?

Do you think that you are ‘racing to the top’ on all of this? Or are you, perhaps, in many ways, racing to the bottom, while also pushing the frontier forward faster?

‘Racing to the top’ is supposed to be the entire reason that your company exists.
