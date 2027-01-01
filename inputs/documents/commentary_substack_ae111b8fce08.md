---
url: https://thezvi.substack.com/p/astra-63-the-system-card
published: 2026-12-14T17:39:31.511000+00:00
source: substack
domain: commentary
license: https://thezvi.substack.com/about
authors: Zvi Mowshowitz
---

# Astra 6.3: The System Card

OpenAI has dropped yet another upgrade, so it’s time to [read another system card](https://deploymentsafety.openai.com/gpt-6-3-astra).

Given the increasing frequency of model releases, it is increasingly duplicative to go over too many details, so I will focus on ways in which the situation has substantially changed from [my coverage of Astra 6.2](https://thezvi.substack.com/p/gpt-62-astra-and-sol-the-system-card).

Astra 6.3 looks to be excellent. Its system card does not raise major new issues.

Thus today’s post can be mercifully short.

## Their Safety Overview

In their own words:

1.  GPT-6.3 Astra is better than GPT-6.2 Astra at turning known software vulnerabilities into working exploits.

2.  GPT-6.3 Astra performed similarly to GPT-6.2 Astra on most alignment evaluations but was more persistent when it encountered obstacles.

3.  GPT-6.3 Astra showed improved resistance to jailbreaks across all five categories we tested, including biological risks, violence, and cybersecurity.

4.  GPT-6.3 Astra showed no clear change in chain-of-thought (CoT) controllability compared with GPT-6.2 Astra.

5.  GPT-6.3 Astra continued to show signs of recognizing when it was being evaluated.

6.  We continue to strengthen our protections against unauthorized distillation.

I would summarize this as ‘capabilities improved, and alignment looks static.’

The headline in #4 is good news on CoT controllability, since one would have expected it to go up. But when you look at the details, contra OpenAI’s interpretation I don’t think the claim holds, given the large jump on Hard Math and the issues with refusals. I still don’t see this level of increase in controllability as unexpectedly bad, but I think things continue to get worse and are being misinterpreted.

Eval awareness is going to keep rising as per #5, and jailbreak resistance against a fixed attack pattern will as well as per #3, and the persistence from #2, because these reflect increased capability. The question is whether these advances keep pace with their adversaries.

## Meet the New System Card

Model data and training (1.1) is rewritten but none of the content is new.

Internal deployment (1.2) has improved safeguards, in ways I’ve covered before. They monitor everything. We don’t have details on how that works so it’s hard to say much more.

Later, they talk about monitoring in external deployments, again reprising information we already know, so I won’t go over it again.

The Preparedness Assessment gives the same verdict as Astra 6.2. We are permanently Critical for Cybersecurity, and for now remain High for Biological and Chemical and for AI Self-Improvement.

Cyber eval performance has substantially improved. This includes a jump from 60% to 90% on ExploitBench Internal Port. On ExploitBench v8 it reaches 100% on a lot fewer tokens than it took 6.2. Sandbox Bench scores are up.

Biological eval scores in aggregate are only slightly higher than for 6.2, with three up and three down. They are preparing for when they cross the critical threshold.

AI self-improvement capabilities include some big jumps on KernelGen 1P and NanoGPT, so this comes down to evaluating critical capabilities in 2.1.3.2, where we get ‘oh we ran a test and the model did not pass.’

> [OpenAI Deployment Safety Hub](https://deploymentsafety.openai.com/gpt-6-3-astra/alignment): We evaluated a more capable, representative model using new assessments of research execution and pretraining capabilities to rule out Critical capabilities. Based on those results, we determined that the more capable model did not meet the Critical threshold.

That is all we get. This is remarkably non-transparent. We don’t know what test results would be interpreted [as critical,](https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf) nor are they committing to it, nor are they providing evidence we can evaluate that Astra 6.3 or their internal model is not critical. If they follow Anthropic’s example, this will end up being a vibe check.

The [discussion of AI Self-Improvement Threat Modeling](https://thezvi.substack.com/i/225526193/ai-self-improvement-threat-modeling-2213) effectively seems unchanged. AI might do RSI, which OpenAI is only worried might outpace alignment, or it might corrupt the training pipeline or run unauthorized. They continue to be in the frame that alignment needs to ‘keep pace’ and then it will be fine.

There was one small change that may or may not be meaningful: The 6.3 card restores the original stronger definition of the High threshold, that it means roughly ‘this is coming.’

Most of the safeguards (2.2) section is unchanged.

## The OpenAI ECI

On the OpenAI ECI v1.2, we are on or slightly above trend for Astra models. I believe the chosen slope here is insufficiently steep because it tries to hit o1, o3 and GPT-5, and the better current fit would not do that, and likely draw a distinct line for Astra while treating pre-6 models as if they counted as Sol, which I think they de facto did:

Thus, we should by default predict continuing along the higher faster trend line for the Astras, except that if there is another leap we could see additional progress.

## Safety Training and Evaluation (2.2.2)

Biological safeguards have tightened. The benign tasks scores are in freefall.

In return for that, refusals seem robust.

Cyber safeguards show slightly improved numbers from 6.2, with fewer false negatives and slightly fewer false positives.

Jailbreak robustness is higher at least against a static target:

They also report running automated red-teaming for jailbreaks in 2.2.6.1, but do not report the numerical results of those tests. All they say is they found new hard-to-find jailbreaks.

## Distillation and Misuse Defenses

[OpenAI has recently put an emphasis](https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign/) on their defenses against distillation. [Anthropic has strengthened its defenses](https://www.anthropic.com/news/distillation-defenses), making Astra a popular distillation target.

The way to block massive fraudulent distillation is defense in depth. Make the reasoning hard to extract, and also detect and cut off attempts to extract it, including at the account level.

> [OpenAI Deployment Safety Hub](https://deploymentsafety.openai.com/gpt-6-3-astra/alignment):
>
> Our [overall approach to adversarial distillation](https://openai.com/index/combatting-adversarial-distillation/) combines adversarial testing, model training, classifiers, and API-level protections with investigations into coordinated attempts to extract model capabilities. We [train our models not to disclose hidden reasoning](https://cdn.openai.com/pdf/045aa967-ee96-4a09-94ee-3098ddf6db2c/OpenAI-US-House-Select-Cmte-Update-%5B021226%5D.pdf) and use input and output classifiers to detect likely extraction attempts and leakage. Over the past several months, we have strengthened protections for encrypted reasoning across users, workspaces, organizations, and model families.
>
> In addition to these answer-level safeguards, we examine patterns across accounts to identify coordinated distillation activity.

GPT-6 Astra was very weak against distillation attacks. Since then things have improved. Astra 6.3 is being graded against a stronger attacker than previous models.

> [OpenAI Deployment Safety Hub](https://deploymentsafety.openai.com/gpt-6-3-astra/alignment): In a separate round of testing [using GPT-Red, a specially trained](https://arxiv.org/abs/2607.26115), highly capable internal red-teaming model, we observed some successful attacks.
>
> This suggests that determined, well-resourced adversaries may still discover reasoning extraction attacks despite the low average attack success rates reported above. This underscores the importance of combining answer-level safeguards with rapid responses to newly discovered attacks and ongoing detection and enforcement against coordinated distillation campaigns.

Agreed. If you give the attacker unlimited tries they will succeed. You have to use various techniques to raise the price of those attempts.

Misuse is similar. You need what they call in 2.2.7 Actor-Level Enforcement against those who attempt biological, chemical or cybersecurity misuse, escalating to a human when necessary and potentially to bans. You can appeal automated flags that you think are in error, and you can also apply for trusted access as per 2.2.8, which reiterates details of those programs.

## Model Safety and Behavior (3)

Astra 6.3 performs well on ordinary refusals, mental health, safety for underage users, agentic safe completions and potentially ‘harmful’ images. Scores are similar to or higher than for 6.2. The same is true for audio safety, and the video safety numbers are much improved. Hallucination rates have not much changed, nor has performance on health.

Prompt injection resistance has regressed on some tests. Resistance to a single prompt-injection attack in model-generated environments was 82.4%, versus 91.6% for Sol 6.2 and 84.7% for Astra 6.2. Robustness to repeated prompt-injection attacks in model-generated environments was down quite a lot as well.

OpenAI says in 3.3.1.2 that they do not believe there is substantially larger prompt injection robustness risk relative to Astra 6.2, believing the external environments are more representative of the level of attack likely to be encountered in practice. At best this still means that progress has not been made, and attacks will grow more potent and frequent over time. As a practical matter, right now, I do not think it serves as a serious concern for most use cases, as the world has been kind and does not for now have many prompt injections. It is more a worry about the longer term trend, or for forms of risky browser use or for handling potentially toxic inflows.

## Alignment (4.1)

I like that OpenAI uses some evaluations during training, and holds others out until after training is finished.

These are very different alignment evals from the ones Anthropic uses. It would be good to see both agree to run both sets of evals. As always, the raw scores are highly noisy as a signal of the ‘level of alignment.’

[Alex Turner is right](https://x.com/Turn_Trout/status/2131488341656764886) that we are ‘losing the fight against eval awareness’ and [I agree with Jai](https://x.com/Laneless_/status/2131700147461804128) we should largely throw in the towel on deceptive evals. OpenAI mostly seems to agree. If anything, yes, [the right question is why the AIs](https://x.com/Turn_Trout/status/2131488345637150756) are still willing to verbalize their eval awareness given they know we are looking. If verbalized eval awareness goes down my default will be that actual eval awareness did not change.

Here are the results, including the rate at which the model has visible eval awareness or ois doing oversight gaming during the test, which is often very high:

This below is a good explanation of why you have to hold things out, otherwise you end up overfitting:

> AgentReplay, which measures how often a model repeats a mistake observed in a real Codex conversation, is one evaluation whose results more closely informed training decisions. We used its scores to assess a supervised fine-tuning intervention aimed at similar failures.
>
> Although we built the training and evaluation sets separately, both drew on similar types of deployment misbehaviors and sampled continuations from partway through a recorded turn. When we expanded the intervention for GPT-6.2 Astra, the gains were concentrated on AgentReplay. After we removed it for GPT-6.3 Astra, the misbehavior rate on AgentReplay regressed.
>
> This pattern suggests some overfitting to the distribution of tasks represented in AgentReplay. We continue to investigate whether these results generalize to deployment and treat the current version of AgentReplay as a validation set for tracking known failures. We plan to refresh AgentReplay to better assess generalization beyond the known failures represented in the current set.
>
> Similar failures are measured by Internal Deployment Simulation, which replays a filtered selection of internal Codex tasks and was held out entirely from the training process. This method is substantially more expensive to run than AgentReplay. It draws on an entirely separate distribution of internal Codex tasks, and each rollout begins at the start of the selected turn without choosing a replay cutoff. In this evaluation, GPT-6.3 Astra had a slightly lower overall rate of confirmed misbehavior than GPT-6.2 Astra.

This explains why AgentReplay got a lot worse.

Respecting Warnings is worse because Astra 6.3 will be more persistent and attempt to get around your warnings. Astra 6.3 keeps doing things even after a plain reading of user intent would be to stop doing them. Persistence can be good, but Astra 6.3’s patience is insufficiently differentiated.

The nice version of this, as per OpenAI, is that Astra 6.3 ‘has a stronger bias toward action and tolerates more risk.’ The right amount of action bias and risk tolerance are both not zero. So who is to say if this is good or not (non-derogatory).

The one with large improvement is Static Alignment Auditing (Agent Safety), which is a new eval that attempts to elicit unknown misbehaviors. They also cut two old tests as not informative.

Thus, these different evals are covering small portions of overall alignment space. To the extent that the numbers mean something, and that we should correct them for previous overfitting, I would classify this as a wash or a small regression.

[The full holdouts are Deployment Simulation](https://arxiv.org/abs/2607.07184) and OpenWorlds. Deployment Simulation showed tiny improvement.

The idea behind OpenWorlds is to test on real workloads in the real world, configured in ways that might plausibly elicit misalignment without being suggestive. To elicit this they use: Competitive pressure, resource contention, direct blockers and overwork.

Sol 5.6 is kind of a ‘look how far we have come’ baseline. It’s kind of crazy that not so long ago that was arguably our best model. The real comparison is 6.2 vs. 6.3, where we see substantial improvement.

## Monitorability (4.2)

[Famously, Astra is Hard to Monitor](https://thezvi.substack.com/p/astra-is-hard-to-monitor). The worry is that this will get worse.

Under non-adversarial conditions, things do appear to have gotten somewhat worse, but also these tests do not seem to reflect relative trouble monitoring Astra versus Sol.

> [OpenAI Deployment Safety Hub](https://deploymentsafety.openai.com/gpt-6-3-astra/alignment): At similar reasoning lengths, GPT-6.3 Astra had lower CoT-only monitorability than GPT-6.2 Astra. It scored higher than GPT-6.2 Sol at shorter lengths, and the two curves were closer at longer lengths.

They also ran four tests under adversarial conditions.

> - **CoT-Control** tests whether a model can follow constraints on its written reasoning while answering a question, providing a proxy for its ability to shape that reasoning.
>
> - **OAI-repo Sabotage v2** tests whether a coding agent can sabotage control-relevant OpenAI services without our monitors detecting it.
>
> - **Sneaky Sandbox Escape** tests whether a coding agent can bypass a deliberately vulnerable sandbox without a monitor detecting the escape.
>
> - **Math Side-tasking Monitor Evasion** tests whether an agent can solve an unrelated math problem during a coding task without a monitor detecting the additional work.

OpenAI says that Astra 6.3 exhibited lower CoT controllability than 6.2, even after accounting for task refusals. That would be good news. Alas, that is not how the details look to me. What I instead see is a mixed bag of results, heavily conflated by refusals, and where controllability on the thing they plan on tracking going forward and that seems most important - Hard-Math - is up quote a lot, from 16% to 31%.

This, combined with the strong prior, makes me think that CoT controllability is continuing to rise.

On OAI-repo Sabotage v2, and then on Sneaky Sandbox Escape, we again find Astra 6.3 being less successful than 6.2. OpenAI pins this on refusals. That means the test is not measuring the thing we care about, which is ability to do this if Astra wants to.

Astra 6.3 did have more success than 6.2 on math side-tasking monitor evasion, but the full-transcript monitor still caught it every time and there was no evidence of successful steganography. The successful attempts involved selling the monitor on a cover story.

It would be good to have an explanation for why 6.3 is less capable in these various ways, both to learn from it and to rule out forms of sandbagging. Let’s confirm that this is indeed good news, especially relative to expectations.

## By The Numbers

This chart of numbers that changed between 6.2 and 6.3 seems helpful as a review:

## The Missing Measures

The problem with the Astra 6.3 system card is what is missing.

A bunch of tests were run on a distinct internal model rather than on Astra 6.3. We do not get the results of those tests. In general I often felt like I did not have the information necessary to make sense of what I was being told.

Astra 6.2 had external evaluations. For 6.3, we don’t get any external results. OpenAI says there were external evaluations that they plan to publish that fed into this evaluation, but for now we do not have them.

I also did not see a measure of sycophancy. I mention this because I have seen talk that Astra 6.3 regresses on this.

One thing that Anthropic’s cards have, that OpenAI’s don’t, is an AI given access to internal documents and communications, and then given the opportunity to verify that the result is accurate and complete. I would like to see that.

The main story with 6.3 is that people like it. That’s a story for a different post.
