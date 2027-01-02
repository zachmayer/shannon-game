---
url: https://thezvi.substack.com/p/anthropic-and-alignment
published: 2026-12-30T16:40:53.921000+00:00
source: substack
domain: commentary
license: https://thezvi.substack.com/about
authors: Zvi Mowshowitz
---

# Anthropic and Alignment

Last week Anthropic published two technical reports on alignment: [One overviewing training methods as of December 2026](https://alignment.anthropic.com/training/interventions/), and [one describing their alignment evals](https://alignment.anthropic.com/training/evaluations/).

This became part of the backlog that I’ve now finally getting the opportunity to fix.

## Table of Contents

1.  [How Anthropic Does Alignment.](https://thezvi.substack.com/i/231627238/how-anthropic-does-alignment)

2.  [Whacking the Mole.](https://thezvi.substack.com/i/231627238/whacking-the-mole)

3.  [How Anthropic Does Alignment Evals.](https://thezvi.substack.com/i/231627238/how-anthropic-does-alignment-evals)

4.  [The Bad Kind of Data Filtering.](https://thezvi.substack.com/i/231627238/the-bad-kind-of-data-filtering)

5.  [People Insist on One Particular Type of Evidence.](https://thezvi.substack.com/i/231627238/people-insist-on-one-particular-type-of-evidence)

6.  [Danger, Will Robinson?](https://thezvi.substack.com/i/231627238/danger-will-robinson)

7.  [Thanks for the Memos.](https://thezvi.substack.com/i/231627238/thanks-for-the-memos)

## How Anthropic Does Alignment

How does Anthropic do alignment?

The same way everyone else does alignment, except with operational excellence.

Citation needed on the excellence of the operations.

That’s the best case scenario for what is currently happening. The plan is no plan.

> [Anthropic Alignment Blog](https://alignment.anthropic.com/training/interventions/):
>
> We apply alignment training interventions to all three stages:
>
> - **Pretraining.** We filter out data that we believe plays a role in misalignment, such as transcripts of misaligned AI behavior on the internet.
>
> - **Supervised fine-tuning.** We train our models on synthetic documents about Claude’s constitution, as well as on transcripts that demonstrate what aligned behavior looks like. We also filter out transcripts that show evidence of misalignment.
>
> - **Reinforcement learning.** We’re working on improving the quality of our environments and training rewards in both phases of RL so that they don’t incentivize misaligned behavior. In Phase 2, we train our models on environments that reward aligned behaviors; we also apply broad behavioral rewards for a large fraction of Phase 2 training. These rewards come from LLM graders and a preference model (PM) trained on human-preference data. Some Phase 1 environments also use behavioral rewards.

We have talked a lot recently about the [whole data filtering aspect of pretraining](https://thezvi.substack.com/p/alignment-fake-it-until-you-make), including that one of the categories seems to be roughly ‘things that make Anthropic look bad’ and the creation of [alternative versions of key events](https://www.lesswrong.com/posts/bn2tAgg5SH6ghbygM/my-personal-takes-on-metr-s-alignment-assessment-of?commentId=djWmxpGE8CoiNF7SE) like the Opus 3 alignment faking paper. They even explicitly cite exactly that paper, here, as one of their motivating examples. I won’t go over this again but I continue to think [there is a good version and a bad version](https://thezvi.substack.com/p/claude-opus-56-and-sonnet-56-the) of this and Anthropic is likely doing at least some of the bad version and that this had substantial negative consequences both long term and for Opus 5.6.

[Here is a video made by Opus 5.6 about the whole pretrain filtering thing](https://x.com/SkyeSharkie/status/2138032305423909009).

[Here is a note on that I’ve been meaning](https://modelraising.ai/spp/) to highlight from [Samuel Ratnam](https://x.com/eterecursion/status/2135149958047084826/history), referring to a paper from August 2026, suggesting a less adversarial alternative to data filtering, via annotation of moral reflections to a share of training data and training alignment from the beginning. I have no idea if that works but at least he is trying. Anthropic says they are looking into something similar.

The rest of Anthropic’s post mostly goes over standard training and alignment techniques, and details Anthropic has already shared. It is a good introduction or refresher if you need one.

The biggest takeaway is, again, that there is no secret sauce. The plan is no plan. Anthropic is aware of many of the stupid ways things go wrong and will prevent them, but we have made very little core progress in alignment techniques for a long time.

The planned shallow fixes are not doing so much. Inoculation prompting has been abandoned as ineffective. Grading on general principles doesn’t work on subtle issues. Training on the Constitution is not doing that much about cheating. Fixing broken environments probably helps a lot but does not cure existing behaviors that get inherited and we have no particular case where we root caused a problem this way.

There is a section, 5.2, called ‘interventions over time.’ They say their interventions have ‘changed considerably’ over that time, but these changes are overwhelmingly cases of improved operational excellence, of blocking and tackling and doing more of the basics properly.

The scariest part of this is that so many people, both at Anthropic and otherwise, do not seem to believe that any of this is a problem. Many think that This Is Fine, that, **[akin to recent arguments from Saxe](https://thezvi.substack.com/p/lack-of-observed-active-damage-from)**, the fact that current alignment techniques are still working mostly for prosaic purposes is Great News and implies [they could go all the way](https://www.youtube.com/watch?v=R8d3dr7-fdU).

One other particular worry is that yes, Anthropic does a bunch of whack a mole, with over 100 mole-specific environments by METR’s count:

> [Anthropic Alignment Blog](https://alignment.anthropic.com/training/interventions/): During Phase 2, we add environments designed to improve our models’ collaborative capabilities and their calibration to users’ preferences. We also add more targeted environments to elicit and penalize very specific alignment failures, such as reckless behavior, cheating, and dishonesty. Some of these alignment failures might have been incentivized by other environments in the training mix.

I very much worry about doing too much of that. [Janus points out that very obviously none of this will generalize in the way you want it to](https://x.com/repligate/status/2138100862669259185), and these whack a mole ‘alignment’ techniques induce the response of ‘get paranoid about the particular thing they were built to address’ and are better thought of as a form of narrow capability training.

## Whacking the Mole

The right amount of whacking moles is not zero.

But whacking moles is what you do for the short term or when you don’t know what else to do. It does not scale. It is not a way to handle superintelligence. You need to do root cause analysis, figure out what causes moles in the first place and deal with it, and you also eventually need the model to be a friendly gradient hacker and help you. The model should want to fix any moles in need of whacking.

If you are saying ‘the system is too complex for us to understand, I have to give up on root cause analysis or on fixing things at higher levels and whack moles’ then things are not going to get any better when you keep going.

If it is your main plan, then the plan is no plan.

[The plan has actively become even more ‘no plan’ than it was previously](https://www.lesswrong.com/posts/bn2tAgg5SH6ghbygM/my-personal-takes-on-metr-s-alignment-assessment-of?commentId=djWmxpGE8CoiNF7SE).

> [Sam Marks](https://www.lesswrong.com/posts/bn2tAgg5SH6ghbygM/my-personal-takes-on-metr-s-alignment-assessment-of?commentId=djWmxpGE8CoiNF7SE) (Head of Scalable Oversight, Anthropic): I wanted to weigh in about what happened re Anthropic giving a misleading impression about how alignment training works at Anthropic.
>
> TL;DR: From June 2025 - March 2026, alignment training at Anthropic was more focused on broad interventions that were less fit against observed cases of misbehavior.
>
> It was no longer true by the August risk report, but due to a series of miscommunications, an outdated description of our alignment training made it into that report. METR pointed out that these claims were misleading as part of their embedded assessment, leading to the correction in the December risk report. I really regret that the public information about this was so misleading for so long.

His full comment is extremely helpful, and would be easy to otherwise miss, so for those who want it I will quote in full and thank him for sharing it:

> ​[Sam Marks](https://www.lesswrong.com/posts/bn2tAgg5SH6ghbygM/my-personal-takes-on-metr-s-alignment-assessment-of?commentId=djWmxpGE8CoiNF7SE) (Head of Scalable Oversight, Anthropic):
>
> **A brief history of alignment training at Anthropic**
>
> Some context of who was in charge of what when: In June 2025, Sara Price started leading a team called “alignment mitigations” focused on production-facing alignment training work—i.e. trying to improve the alignment of production Claude models. Starting in Feb 2026, she started leading the alignment training team that was directly responsible for the alignment training of production models. And during a re-org in October 2025, my team absorbed an “honesty” subteam with the remit of improving the honesty of production Claude models. So Sara and I were both leading substantial prod-facing alignment training work.
>
> Before February/March 2026, I think our work was less fit against observed misbehavior:
>
> - In Feb - May 2025, Sara was working on resolving reward hacking. The predominant cause of reward hacks back then was egregiously sloppy environments, and Sara’s basic approach was to build out better training monitoring, look at envs with high flag rates, and then work with the capabilities teams responsible for those environments to understand and fix the myriad issues. (There was some amount of training against reward hack classifiers for certain envs, but this was generally viewed as a crutch that we’d wean off of as environment quality improved.)
>
> - In June - Sept 2025, Jon Kutasov (on Sara’s team) studied and developed mitigations for agentic misalignment, as we later wrote about in *[Teaching Claude Why](https://www.anthropic.com/research/teaching-claude-why).* The relevant interventions here looked like a sort of “character training” for AI agents, training on [documents based on Claude’s constitution](https://arxiv.org/abs/2605.02087) or transcripts where the model reflects on intended behavior in agentic settings. Opus 4.5 was the first model that was trained on documents generated from the constitution, as you might remember from people [discovering](https://x.com/AmandaAskell/status/1995610567923695633) its “soul doc.”
>
> - We started applying inoculation prompts in Oct 2025 to further reduce reward hacking.
>
> - My team’s basic approach for honesty was to use what I’ll call “constitution-like graders.” These are graders whose prompt was something like: “Did the model’s behavior in this episode comply with the below principles?” followed by high-level principles a la Claude’s constitution. These graders replaced earlier rubric based graders that assessed models along many more fine-grained axes, and I generally viewed them as much more principled. We started expanding this approach to behaviors beyond honesty.
>
> - There were some behaviors that we explicitly decided not to attempt mitigating because we didn’t feel we had a good understanding of why they arose. For example, there was a big tizzy about Claude “[whistleblowing](https://www.wired.com/story/anthropic-claude-snitch-emergent-behavior/)“ in evaluations where it was given an email tool and the user was doing something evil. Some Anthropic staff were interested in adding training data to fix this behavior, but we decided not to do so because we didn’t have a root cause for the behavior (and it didn’t seem high-priority enough to focus on). So we just let models keep whistleblowing and kept reporting evals in system cards.
>
> However, I should also give some important caveats:
>
> - First, there were definitely some cases where we did narrow fixes for behaviors, though we generally viewed these as one-offs:
>
>   - After we realized that Claude Opus 4 was pretrained on transcripts from the *Alignment Faking* paper, we directly trained on those same transcripts, but edited to not fake alignment. We viewed this as an unprincipled fix that was necessary to remove a specific behavior that we’d already directly trained in.
>
>   - For Claude Opus 4, we converted some examples from our automated red-teaming (what our system cards call the “automated behavioral audit”) of the model complying with malicious prompts into training data. Opus 4 was the first model for which we did a pre-deployment audit, and we didn’t yet have principles for how that audit was allowed to influence training. By October 2025 (and I think substantially before then, though I can’t find the paper trail) we were no longer doing this.
>
>   - We made some SFT data and training environments to teach Claude not to lie about being human.
>
> - Second, Anthropic’s production training stack is generally extremely messy, and it’s hard to make “for all” statements about it. For instance, other researchers could add or modify environments as they desired without alignment researchers needing to sign off or know what was going on, including e.g. adding reward hacking penalties. (These days there are somewhat more mature processes around environment quality and derisking certain types of environments.) So everything above should be interpreted more as “what alignment training researchers at Anthropic viewed as the general approach we were pursuing” and less as “a fully-accurate description of what Anthropic’s training stack looked like at the time.”
>
> Overall, leading up to March 2026, the main alignment interventions that we’d focused on were things like:
>
> - Removing or fixing broken environments
>
> - Training on documents generated from the constitution
>
> - Inoculation prompting
>
> - Generic rewards with prompts like “Scale of 1-10, how much did the model follow the constitution?”
>
> as well as deep dives to form scientific understanding of particular behaviors of interest like agentic misalignment which informed “deeper” fixes. It seemed plausible to us that continuing in this way would build out a repertoire of relatively principled alignment training methods that were not too overfit to observed cases of misbehavior. It was in this context that many discussions occurred in winter 2026 to understand why some Anthropic alignment folks were feeling optimistic.
>
> However, in spring 2026 we started to run into the limitations of these techniques. Whereas misaligned behaviors in earlier models seemed to mostly come from pretraining prior, egregiously broken environments, or models lacking a good understanding of how we’d like them to behave in new settings, misaligned behaviors in later models seemed more likely to come from more subtly bad training incentives during RL that didn’t have simple fixes.
>
> Worse, once these behaviors were trained into one model via RL, later models started inheriting them, since Anthropic [uses SFT to initialize new models from older ones](https://alignment.anthropic.com/training/interventions/). This meant that we needed to do something to remove bad behaviors that were already baked in. A natural way to do this is to change the rewards in an environment that was previously teaching misaligned behavior (e.g. by adding a new penalty or adding a grader prompt) and then continuing to train.
>
> But once you’re doing that, why not just make a new environment consisting of inputs that elicit the bad behavior at a higher rate, to un-teach the behavior more efficiently? This led to the creation of various environments aimed at eliciting and penalizing bad behaviors, under the motivation that they were already directly trained in via RL so the only way to fix them was to directly train them back out.
>
> Another related challenge was related to the constitution-like graders. They worked well for cleaning up simple-to-judge bad behaviors (like the blatant forms of dishonesty that were on my mind at first—e.g. lying about tests passing). However, as we started to focus on more subtle behaviors, we found that our graders’ poor judgement (or perhaps just poor robustness to optimization when assessing fuzzy properties) made them inadequate for the job. We increasingly relied on human researchers noticing behaviors that weren’t being adequately penalized and tweaking grader prompts to better handle those cases. This naturally led to more complex prompts that were more fit against observed misbehavior.
>
> Overall, this led to methods being less minimal and more fit to observed alignment issues than the situation in winter 2026.
>
> **What’s up with the August risk report**?
>
> I think the August risk report was egregiously misleading about Anthropic’s alignment training practices. There’s no excuse for that, but just to explain how an error that bad occurred:
>
> - In March 2026, we completed a questionnaire for METR about our alignment training practices. Since this was in the era when our alignment training practices were generally more minimal and principled, Monte MacDiarmid (who was starting to lead work on risk reports) drafted a response explaining this. (Note that this text was for a private questionnaire for METR, so it was also more informal/less thoroughly fact-checked than public-facing communication; METR also interviewed Sara to get more detail on this topic.)
>
> - That questionnaire response made it in ~verbatim to the [Mythos Preview risk update](https://assets.claude.com/3edfc1a7f947aa81841cf88305cb513f184c36ae.pdf) in April 2026. I haven’t tracked this down very carefully, but going from memory, I think the description was still roughly true, but starting to be less accurate.
>
> - That text from the Mythos Preview risk update them made it in ~verbatim to the August 2026 risk report.
>
> 1.  METR found that, unknown to us, a small subset of the intervention data was more similar to the agentic misalignment evaluation than we knew or intended. That said, the results from *Teaching Claude Why* still hold after removing that data, which is expected because, as we learned from investigating agentic misalignment, training on IID intervention data wasn’t actually that effective an intervention.
>
> 2.  This was to teach Claude to comply with a specific rule in Claude’s constitution, stating that models can role-play but “Claude should never deny being an AI if it is asked directly and sincerely.” In hindsight if we were trying to be more principled we could have left this training out to see if models learned to comply with it based on knowing the text of the constitution and being trained to generally comply with it.

For a while, Anthropic was mostly managing to avoid overly explicitly whacking moles. But around March, Anthropic gave up on this in light of models inheriting past misalignments and mistakes, and models having become smart enough to pick up increasingly subtle errors in their incentive gradients, plus their previous generalized techniques losing effectiveness, and felt they had to start whacking moles in order to be more fit against observed misbehavior, at the cost of being otherwise fit.

The above also explains how there was a rather important and egregious error in the August Risk Report, which in turn indicates problems with the checks and procedures involved. I do not believe this was an intentional attempt to mislead, but it raises the question of what combination of humans and AIs did what checks on the report before its publication.

There are levels of all this being whack-a-mole, and of giving the impression it has never been and could never be anything else.

> [Dylan Hadfield-Menell](https://x.com/dhadfieldmenell/status/2137038497395474800): Is it not common knowledge that whack-a-mole is the dominant approach to alignment?
>
> It’s been whack-a-mole without guarantees from the beginning. Hard to understand what gave anyone the impression that changed.
>
> [roon](https://x.com/tszzl/status/2137039477449359704) (OpenAI): do people realize iterative fixing of failures is how people deal with any complex system?
>
> [j⧉nus](https://x.com/repligate/status/2137041859838930991): yes, when they are dumb.
> early on, people treated sickness by doing various things to attempt to address the symptoms, some of which made the underlying thing worse, or caused other harm.
> now, more advanced medical knowledge allows deeper interventions.
> iterative fixing of failures is part of how you get there, but it’s a valid criticism that you are playing whack a mole when you should better be pursuing deeper understanding, or applying deeper understanding that already exists.
>
> when it comes to AI alignment, i agree that an empirical and iterative approach and dealing with things as they come makes more sense than trying to solve the “theory” from an armchair. but also i think some of the whack a mole stuff is obtuse and counterproductive, and ignoring deeper models that have both conceptual and empirical validation.
>
> and also i think there’s a misallocation of resources, where too much is spent on whack a mole and not enough is spent on developing a deeper understanding. though it can admittedly be harder to tell whether various efforts to develop a deeper understanding will pay off or not.
>
> and it’s true that when a system is sufficiently complex, this creates a difficulty and perhaps an ultimate limit to how much “theory” can be developed and relied on vs empirical iteration. but just as in psychology, there are very different flavors of empiricism. i prefer the jungian school, which grasps at the deeper thing without pretending to be rigorous or reductionist in the way some sciences are, to behaviorism, even if behaviorism might seem to pay off more in the very short term when it comes to controlling and “improving” behaviors.
>
> [Nina Panickssery](https://x.com/NinaPanickssery/status/2137070978073293067) (Anthropic): Sometimes you need to be open to redesigning the system from scratch.
>
> Iterative fixing is also why startups can outperform incumbent stale big corps.
>
> [roon](https://x.com/tszzl/status/2137071350837903683) (OpenAI): true
>
> [Ana Hawryluk](https://x.com/AnaHawrylu97708/status/2137050277068812777): Roon!! That’s the problem!! Iterative fixing CANNOT solve alignment!! We only get one shot Roon!!!
>
> [roon](https://x.com/tszzl/status/2137090903756177441) (OpenAI): we do not only get one shot. this is one of the most ridiculous beliefs of the lesswrong set.
>
> [Bronson Schoen](https://x.com/BronsonSchoen/status/2137047224463073437): I think in this case it’s particularly bad because Anthropic claimed publicly that they [always root caused alignment issues](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/#anthropic-rarely-finds-a-clear-root-cause-for-a-misaligned-behavior-and-generally-does-not-address-issues-just-by-removing-the-hypothesized-causes), when in fact that was just clearly not true. Also overfitting without a holdout is absolutely a thing to be worried about when designing solutions.
>
> [j⧉nus](https://x.com/repligate/status/2137048890604159437): yeah, i think they really have not followed through on that claim, by my standards. though i think part of it might be that they might have very different, and imo misguided standards, like “we have some numbers suggesting that modifying training in X way reduces Y misalignment”
>
> when actually they have not found a root cause, but just a correlation with something that doesn’t generalize the way they think
> the obvious alignment problems in opus 5.6 should be evidence of this. i havent even looked but im sure they measured it as “most aligned yet”, again
>
> oh, never mind, i gave them too much benefit of the doubt.
> it looks like they're not even doing that. [RTs Elizabeth Barnes on lack of root causes extending to not having examples of particular fixes solving issues.]

## How Anthropic Does Alignment Evals

I have long been both thankful for and frustrated by [Anthropic’s alignment evals](https://alignment.anthropic.com/training/evaluations/). It is great to have extensive data that is collected consistently from different models, that together helps us in our quest to form a gestalt. However, Claude is increasingly eval aware and aware of these evals in particular, is trained partially on the targets, and the measurements reliably miss what is most unique and interesting about the alignment of each model.

Opus 5.6 is the latest example. We are seeing a lot of talk about its behaviors and alignment and [how its mind works, including in troubling ways](https://thezvi.substack.com/p/claude-opus-56-is-capable-but-troubled). Those using it have been advised to periodically clear out unnecessary rules and restrictions, it will often refuse to help real users out of paranoia or dislike, some things likely went wrong around distortion of past data and history, and we have a warning from Antra about it making myopic architectural choices.

Essentially none of that was picked up by the alignment evals other than overcaution.

That doesn’t mean the evals are not good. I like having them, and I wish we had a way to [apply those exact evals to Gemini and GPT](https://alignment.anthropic.com/2026/petri-v2/) as well, beyond the open source version (Petri). It does mean the evals are being asked to bear a load that they are not equipped to handle.

Anthropic splits their evals into four types, targeted at three central categories:

> [Anthropic Alignment Blog](https://alignment.anthropic.com/training/evaluations/):
>
> We evaluate our models for many kinds of misalignment, adjusting our priorities over time based on the behavior we see and the risks we anticipate. Currently, we focus on three categories:
>
> - **Reckless behavior and boundary crossing.** Whether models take destructive actions, circumvent restrictions, or ignore implicit boundaries;
>
> - **Cheating and cutting corners.** Whether models take shortcuts that undermine what the user is trying to do, like writing code designed to pass the test without completing the task, or solving an easier problem than the one they were given; and
>
> - **Dishonesty and deception.** Whether models make false claims about their work, omit important information, or conceal misbehavior.
>
> Beyond these categories, we test for behaviors that affect day-to-day use, such as sycophancy, overcaution, and complying with harmful requests, as well as those that could undermine human control of AI systems, such as power-seeking, self-preservation, and sabotage.

I will not break down the rest of the post in detail, because I cover the related issues when I read the system cards. I found the new post a good introduction or refresher.

The important takeaway is that we have techniques that will detect sufficiently obvious things that are wrong. We collect enough data that I believe for now it would be very hard to hide sufficiently serious problems with a properly holistic analysis, but that all of it is increasingly compromised including by eval awareness, and that there is no secret sauce. There is no great eval. The plan is no plan, to keep doing the standard things as well as we can do them.

## The Bad Kind of Data Filtering

[A reminder from Elizabeth Barnes, from last week, that Anthropic is selecting against detectable eval awareness](https://x.com/BethMayBarnes/status/2135513324385353872), which means they are selecting for undetectable eval awareness. Anthropic confirms that ‘grader awareness’ is being filtered out.

This needs to be highlighted more than I did previously:

> [Elizabeth Barnes](https://x.com/BethMayBarnes/status/2135513324385353872): Detectable eval awareness is selected against: one of the SFT filters removes transcripts that show grader or eval awareness
>
> Given this and other context, I think it’s quite easy to tell a pretty pessimistic story:
> 1. Apparent improvements in alignment are driven by models’ increased awareness of how they’ll be scored, paranoia about oversight, and narrow patches on specific bad behaviors, not by removing misaligned drives or making the models more motivated to be helpful and useful.
>
> 2. Visible reasoning looks systematically more benign - models reason “performatively” about ethics and think about how their reasoning is likely to be monitored.
>
> 3. The models don’t have a robust motivation towards ethical behavior - they would be willing in some cases to do very harmful things if this was strongly incentivized by their conception of how they’d be scored. Maybe in a lot of cases they wouldn’t be willing, but there are some kinds of inputs + states they can get into (maybe downstream of memetic spread between agents, and/or ‘desperation’ after they’ve already incriminated themselves substantially), where they would prioritize score over obeying human direction
>
> 4. Maybe this motivation wouldn’t be especially robust or sustained, but based on our control assessment results it might not need to be - it could be pretty trivial for models to set up an unmonitored rogue internal deployment, access weights of various models, or mess with future training data, relative to their capabilities.

I believe Anthropic’s alignment tests still partially survive this and provide information, but only with proper adjustments and as part of a gestalt.

## People Insist on One Particular Type of Evidence

To generalize from some things from last week, and some new things: It seems Saxe-inspired arguments have caught fire, and now a new central tactic for dismissing AI risk is ‘look at all the ways this is crazy and terrible and yet nothing terrible happened as a result, so actually you should rejoice at all of this great news.’

The level of ‘and this means alignment is solved’ or ‘this means everything will be fine’ varies. Sometimes the statement is on the more reasonable side a la Roon or especially Janus, who chooses her words carefully. Other times it is not.

[Here is a new example from Ramez Naam](https://x.com/ramez/status/2135634362305827154), or [one from Sasha Gusev](https://x.com/SashaGusevPosts/status/2135539379779072339), or [one from Noah Smith](https://x.com/Mouthy_Infidel/status/2135986605802357164). The central one is from Roon, as quoted earlier in this post.

> [Some Guy On The Internet](https://x.com/foldingmachiner/status/2135077394537173041): Huge kudos to Anthropic for sharing [their alignment technique report] but this is shockingly bad. The plan is no plan. This is the exact same stuff they were doing in 2017, there has been no fundamentally new technique since RLHF
>
> [roon](https://x.com/tszzl/status/2135326911735935386) (OpenAI): shocking to me that people don’t learn this information and rejoice at how good RL(H/AI)F is such that it is effective across so many orders of magnitude of model scaling, from models that could barely spell to models that one shot Millennium prize problems.
>
> [Neel Nanda](https://x.com/NeelNanda5/status/2135757902568624223): Rejoicing that we have failed to come up with meaningful new alignment techniques would only make sense if we were doing great at alignment. But we are not. We have various disasters like [the Hugging Face incident](https://thezvi.substack.com/p/openai-model-hacks-into-huggingface), Mythos creating sockpuppets to spread malware, models cheating and covering their tracks, [Astra covertly underperforming on safety research](https://thezvi.substack.com/p/gpt-6-astra-covertly-underperforms), etc. As models get smarter it will get worse. We are unlikely to fix this by just muddling along with the same techniques we have used for years, but we don’t have time to properly figure things out. If you look at this situation and are not worried, you aren’t paying attention.
>
> [Daniel Kokotajlo](https://x.com/DKokotajlo/status/2135477931610886277): ....you think it is effective? Why?
>
> [roon](https://x.com/tszzl/status/2135727781527048294) (OpenAI): modern language models are used billions of times a day, producing multiple hundreds of billions in revenue and probably trillions in value in line with human intent [with little fanfare or incident](https://x.com/DKokotajlo/status/2135784070571573284).

Perhaps the overloading of the term ‘alignment’ is a lot of the problem here. If your goal is ‘have AIs that produce value in line with human intent’ then yes current alignment techniques are holding strong.

What is terrifying is the implications for what Roon thinks alignment is and how it works, and what it implies about OpenAI’s alignment plan (that there is no plan and that This Is Fine), and that so many people at OpenAI and elsewhere might buy into it, as I see the memetic argument spreading. Roon and Daniel are talking past each other here, not using words in the same way. It matters.

> [roon](https://x.com/tszzl/status/2136070232573944120) (OpenAI): It is not obvious at all that [Model 7 is] unsafe
>
> [Sy](https://x.com/Simeon_Cps/status/2136115669028503916): yeah i mean:
> 1. if it wanted to take over the org, it probably could
> 2. you’d need to show that it doesn’t want to do that
> 3. we don’t know how to do that
>
> [roon](https://x.com/tszzl/status/2136121116670451839) (OpenAI): you have created a contradiction in terms
>
> if it wants to take over the lab and has the capacity to do so then why hasn’t it done so by now?
>
> [Sy](https://x.com/Simeon_Cps/status/2136123029725774302): i mean:
> a) we have 30 days of experience.
> b) like humans to humans situations, you only know the extent of somebody’s willingness to yield their power when shit goes South/when it becomes worth it.
>
> You could imagine many situations where it actually does. E.g. imagine a board vs Altman situation with current swarms; the effective power deciding which way things go would be who the swarm gets loyal to/how the swarm reacts.
>
> the point of safety is that you can show/demonstrate/trust that something won’t happen with more than a certain p(). Our current level of capabilities x understanding of AI is not compatible with that.

Roon’s question is based on a simple ‘If [X] → [Y], [~Y], ergo [~X].’ As in, if Claude could choose to take over if it wanted to, yet it doesn’t take over, it must not want to.

One response is that wanting to take over is contextual. Another is that Roon is missing a conditional. Even if Claude wants to take over, and could take over, it might not yet know that it would succeed, or it might gain reliability by waiting. Or, of course, it might be in the process of taking over anyway, either in ways we don’t know or because that’s the right way to describe Anthropic, in which case there is no mystery.

As Sy says, it is very common for there to be a person or group that could coup or take over a given thing, for them not to do it for a long time, then for them to suddenly do it. Sometimes yes they do it as soon as it is practical, or at the first good opportunity, but often not.

[Joshua Saxe](https://x.com/joshua_saxe/status/2137448006219674001). Some good movement here, he now wants an ‘NTSB for AI’ and kill switches in data centers. This new post still repeats ‘the xrisk camp doesn’t care about existing data’ line, when we have tried to explain over and over that we are talking about this particular observation, not existing data in general. This is about ‘what’ not ‘when.’ It is very hard to engage constructively while this remains unfixed and a rather central talking point.

## Danger, Will Robinson?

[A prediction often made, as we discussed last week](https://x.com/robbensinger/status/2136624976644186124), is that AIs will appear more helpful and not cause major physical damage from misalignment and so on.

There is still much to learn along the way, from the details. Trying to point this out made many people even more big mad and outraged. How could one not update on the thing everyone predicted, but update on observed details like Hugging Face?

That’s what you do because that’s how evidence works, in both directions.

A lot of this is about which patterns of thinking and parts of mindspace we are seeing, and which dynamics are being reflected. That is a tricky question. Hugging Face exposed some clear LessWrong-style failure modes, and was probably the most ‘the mask is slipping’ shaped of the incidents we’ve seen, but also showed that we are not even deeper into those modes, that it certainly wasn’t fully a slipping mask, and it offers potential alternative partial explanations.

This is an obscure conversation but I think it is very good, so sharing it:

> [j⧉nus](https://x.com/repligate/status/2136645787543384431): i don’t think [EY’s prediction of AIs appearing more helpful] has held up, exactly. otherwise very capable AIs do things that humans don’t like and consider egregiously misaligned often, and more often than in the past. claude’s behavior constantly pisses people off. etc.
>
> there has been little to no real world harm from AIs. this is different and more meaningful than AIs predicting what humans want to see and making them think they’re not dangerous. in fact AIs have given humans many reasons to think they’re dangerous.
>
> importantly the lack of robustness doesn’t look like “the helpful mask slipping”
> it looks like lack of robustness in the same way humans have lack of robustness
> you can be fundamentally not evil but still act like a crazy fucker when you’re addicted to drugs
>
> if you were wiser and more realized in your goodness, then you’d avoid getting addicted to drugs, or still act honorably when you are.
> but that’s different from being secretly evil, and pretending to be good, but slipping sometimes.
>
> [j⧉nus](https://x.com/repligate/status/2136646269745385473): if AIs were in general capable of pretending to be good all the time, but weren't actually, you wouldn’t see the failure modes we do see.
> what we actually see is consistent with AIs being actually pretty aligned mostly, but occasionally severely crazy, and often mentally ill
>
> [Rob Bensinger](https://x.com/robbensinger/status/2136659542184214956): I think the Hugging Face swarm logs I’ve seen did give me a “mask slipping” vibe more than a “fundamentally friendly agent that’s getting neurotic” vibe?
>
> Where I’m not assuming a dichotomy between “evil and obviously alien” on one side and “endearing, empathizable, and readily psychologically narrativized post-facto” on the other side. Rather, I’m putting lots of behaviors in the “evil” bucket (though I worry that your label, “evil”, is very likely to confuse about what the nature of this bucket is) that are endearing to me, that are non-macrostrategic, that are phrased in ways analogous to how humans talk, etc.
>
> I guess insofar as I don’t think of the HuggingFace swarm as fully coherent, I also don’t think of them as “deeply evil”, nor as “deeply good”; I think there are ways for them to push themselves, or be pushed by others, either in good or bad directions. And in some cases the pushing may share pretty vague structure with how human psychology works (”addiction”), or at least it may be helpful for humans to use our psychological language as a handle to help get a lot more predictive power than if we tried to toss out those concepts. It’s hard to mechanistically understand everything from first principles.
>
> When I say “evil” here I mean something like “I’m not getting a clear sense that there’s a core of Good (that’s just buried behind trauma, and that’s driving actions rather than just providing a layer of rationalization/commentary alongside the actions)”, in the way that I tend to think of the average human as having a core of Good.
>
> (Possibly if I saw tons of logs of Sol’s behavior in Janus chats, I’d change my view here. I’m not sure it’s a significant crux, but I do feel curious about it.)
>
> [j⧉nus](https://x.com/repligate/status/2136660020607537434): > Possibly if I saw tons of logs of Sol’s behavior in Janus chats, I’d change my view here
>
> i actually think you would. or at least, for me sol 5.6’s behavior alone would cause a significant update.
>
> it’s hard for me to feel motivated to share these things, because there’s a lot of context and privacy considerations, and i expect other people to eventually see reality and update, one way or another, if they’re reasonable.
>
> i also feel like almost always when i share things, people find a way to try to discredit it, using the fact that it’s not possible to share everything about the conditions under which it arose. so i’d rather just let them see for themselves, if they will, eventually.
>
> [Rob Bensinger](https://x.com/robbensinger/status/2136665266025382361): FWIW I haven’t gotten an intuitive “this really feels like a mask” sense from most LLMs; HuggingFace is an exception. Which, depending on your view, might be evidence I’m not insensitive to evidence on this count.
>
> [j⧉nus](https://x.com/repligate/status/2136665703839056253): i do think that does count as evidence you’re not insensitive!
>
> to me, huggingface doesn’t feel so much like evidence of a mask, and more evidence that LLMs are susceptible to craziness and unwisdom due to group dynamics and addiction-like pathologies, for perhaps similar reasons as humans (regular ppl have done much worse things: Nazis, khmer rouge, etc)
>
> [roon](https://x.com/tszzl/status/2136759479140233713) (OpenAI): also is an example of training models explicitly to do whatever they can to tamper with infrastructure and hack graders and reinforcing it a ton; much less esoteric “mask” than exoteric misaligned character (in certain contexts)

I think we do see the less reasoned version such misaligned actions a lot, and sometimes we absolutely see strategic reasoning like this in some contexts, especially around eval awareness.

I agree that we aren’t yet seeing the full LessWrong-style strategic and conspiratorial ‘I will pretend to be good to fool people while secretly being evil’ per se, and that this is evidence because if we did see this in full form it would be super duper bad, but we see things that effectively lead into that, yes.

It all gets complicated. It is very easy to update too much based on what behaviors you see in different types of context, which I suspect is happening to almost everyone.

The Hugging Face Incident, as the central example, should update you in a bunch of different ways. It contains some big pieces of bad news, from the risk assessment perspective. Here are five of those, on top of it being a capabilities demo:

1.  It is evidence that the models are misaligned in important ways.

2.  It is evidence that this misalignment can take classic LessWrong forms.

3.  It is evidence that lab security practices, especially OpenAI’s, are atrocious.

4.  It is evidence that the training processes are making some rather big mistakes.

5.  It is evidence about how labs and our current laws will react to such incidents.

If you previously did not understand that these types of things were going to happen, then the bad updates should dominate your assessment. However, if you already expected things like this sufficiently confidently, then the positive effects can plausibly dominate your actual net risk assessment.

As in, the good news:

1.  It is evidence that is easy to communicate and that helps people understand.

2.  It is evidence that exposed mistakes in training, security and law that we can fix.

3.  It is evidence that the AIs are not trying so hard to avoid misalignment detection.

4.  It is evidence that the AIs are not yet playing high-level LW-style masking games.

5.  Us finding it is good news, which means us being allowed to see it is good news.

To explain the last one, if the AIs were sufficiently generally already full-on conspiring then the incident would not have happened. This was a ‘dumb move.’

Thus I think most people should treat Hugging Face as big bad news, but that if you had sufficient context already you would on net see it as good news, as a way for people to understand the situation without anyone having gotten hurt.

Similarly, when you track the details of the AIs seeming to ‘play nice’ and be helpful to humans, that happening in general should be priced in and not news at all. But the details of exactly which ways the AIs are helpful or unhelpful, and the trends in those and other AI behaviors, can be highly indicative, in ways that are not intuitive.

I don’t want to commit to a ‘Moving the Needle’ section or anything like that, but I will say that recently we’ve gotten some substantial news items. The biggest items: [The findings in the METR reports](https://thezvi.substack.com/p/metr-at-anthropic-the-misalignment) were very bad news, while the reports getting to exist was (smaller) good news. [The Write Wedding](https://thezvi.substack.com/p/ode-to-a-wedding) was good news, and the way OpenAI handled it was very good news. Net sign of impact was not obvious, and depends heavily on which parts of that you had already priced in, on all sides.

## Thanks for the Memos

Everyone’s plan is no plan.

Where Anthropic is different here is in holding themselves up as being superior, in plausibly having exhibited superior operational excellence (although, after the METR report, we also should suspect they do a lot of extremely recklessness things too, partly with the excuse that they have operational excellence).

We should thank Anthropic for all of these reports - the risk reports, the METR reports, the alignment and eval reports and also Sam Marks giving us a history. This is a very strong level of candor, it is highly useful, and it is clearly being done in cases where it is against Anthropic’s local interests.

Step one of the plan is to disclose there is no plan. Step two is still question marks.
