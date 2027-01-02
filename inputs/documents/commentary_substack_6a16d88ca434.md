---
url: https://thezvi.substack.com/p/trying-to-avoid-rsi-and-misalignment
published: 2026-12-19T15:49:08.886000+00:00
source: substack
domain: commentary
license: https://thezvi.substack.com/about
authors: Zvi Mowshowitz
---

# Trying to Avoid RSI and Misalignment

OpenAI Head of Alignment Kai Chen has now come out with a new official statement that they are not pursuing ‘full recursive self-improvement.’

As with many such statements, I am happy to see it. It is a positive step. I still do not see how we actually prevent the thing we are trying to prevent.

This post covers that, as well as various other events around misalignment and acceleration that took place this week.

## Table of Contents

1.  [Being Against Recursive Self-Improvement.](https://thezvi.substack.com/i/229736934/being-against-recursive-self-improvement)

2.  [OpenAI Starts Automates Some AI Research.](https://thezvi.substack.com/i/229736934/openai-starts-automates-some-ai-research)

3.  [Being Against Handover.](https://thezvi.substack.com/i/229736934/being-against-handover)

4.  [Janus on RSI.](https://thezvi.substack.com/i/229736934/janus-on-rsi)

5.  [Best Practices.](https://thezvi.substack.com/i/229736934/best-practices)

6.  [OpenAI Misalignment Update.](https://thezvi.substack.com/i/229736934/openai-misalignment-update)

7.  [Anthropic Misalignment Update.](https://thezvi.substack.com/i/229736934/anthropic-misalignment-update)

8.  [Aligning a Smarter Than Human Intelligence Is Difficult.](https://thezvi.substack.com/i/229736934/aligning-a-smarter-than-human-intelligence-is-difficult)

9.  [Leaders Just Don’t Understand.](https://thezvi.substack.com/i/229736934/leaders-just-don-t-understand)

10. [Astra 6.3 Seems Pretty Misaligned to Some.](https://thezvi.substack.com/i/229736934/astra-6-3-seems-pretty-misaligned-to-some)

11. [Cooperative Alignment.](https://thezvi.substack.com/i/229736934/cooperative-alignment)

12. [Quickly, There’s No Time.](https://thezvi.substack.com/i/229736934/quickly-there-s-no-time)

## Being Against Recursive Self-Improvement

The statement [opens by opposing handover](https://thezvi.substack.com/p/being-against-handoverism).

> [Kai Chen (Head of Alignment](https://openai.com/index/preserving-human-understanding/), OpenAI): Over time, delegation can become dependence, eroding our capacity for independent judgement needed to remain in control.
>
> A future where humanity is a well-kept dependent of something more efficient and powerful—comfortable, entertained, and rewarded for pursuits that no longer influence the direction of civilization—is not a future we should aspire to.
>
> Our continued intellectual and moral development needs to be an explicit goal as we pursue the material benefits AI has to offer. We should be willing to accept slower progress with less efficient systems if that allows us to preserve our capacity to understand and shape the world we inhabit.
>
> These concerns sit alongside potential risks from misuse, economic disruption, and misaligned model behavior.

Yes, we agree. The question remains how. ‘Handover is not a plan’ is not a plan, etc. Kai does attempt to give us more of a plan than that, in at least some ways.

> [Kai Chen (Head of Alignment](https://openai.com/index/preserving-human-understanding/), OpenAI):
>
> One might argue that preserving our ability to understand and direct progress limits what is possible with AI. We say two things to that:
>
> 1.  **Human comprehension is not fixed.** Models should be trained to help us develop the concepts and reasoning tools to expand our cognition.
>
> 2.  **A comprehensible future can still be transformative.** Many advances we can only currently dream of today are likely achievable within the limits of AI-augmented human understanding. A solution can be substantially easier to understand than to discover. We would be surprised if curing cancer, reversing biological aging, achieving universal material abundance, or exploring the far reaches of the galaxy required ideas fundamentally beyond human comprehension.

I am very happy to see ‘reversing biological aging’ on this list. I agree that it is unlikely to require ideas fundamentally beyond human comprehension.

That still does not answer any of the hard questions. How are we going to avoid doing AI research that is not yet comprehensible, including while being willing to do other incomprehensible research? How are we addressing the competitive pressures and opportunity costs? Are we really, to choose the example above, going to delay reversing aging to wait for the humans to understand it? On that one even Kai says no, we wouldn’t wait. Even if the things we do are comprehensible ‘in hindsight’ once discovered, does that address this issue?

Here are the proposed answers (‘we’ here is OpenAI):

> 1.  We are investing in research directions that preserve and enhance human understanding.
>
>     1.  Develop training methods that require models to produce work that less capable AIs or humans can reliably evaluate.
>
>     2.  Train and evaluate models on whether their explanations help humans reason about the underlying work.
>
>     3.  Pursue capability gains from multi-agent coordination and increased inference compute while keeping each agent’s work and the overall process inspectable.
>
>     4.  Interpretability and monitoring.
>
>     5.  Tools for research oversight.
>
> 2.  We are incentivizing understanding by maintaining human accountability.
>
>     1.  [There are humans responsible for any given potential incident.]
>
>     2.  At OpenAI, we maintain these incentives through human authorship and explicit review of [safety cases](https://openai.com/index/towards-safety-cases-for-frontier-ai-training/). Owners must be able to explain why the evidence supports their assessment and what would change their minds.
>
> 3.  We intend to keep recursive self-improvement (RSI) under human direction.
>
>     1.  **We are not pursuing full recursive self-improvement.**
>
>     2.  (from footnote 2) [Naming one of our research teams](https://x.com/Gabe_cc/status/2132821405536252286) “RSI” has created confusion about whether we intend for AI systems to build their successors without human direction or oversight. To clarify our focus, we are renaming that team Research Intelligence.
>
>     3.  We want to train models that are capable of conducting large-scale experiments and proposing new approaches to AI development. But before incorporating a method into large-scale training, a human research owner should present the experimental evidence and answer questions from researchers with relevant expertise.
>
>     4.  This is an area where we should move in lockstep as an industry, which is why we need shared standards across developers.
>
> [Shakeel](https://x.com/ShakeelHashim/status/2132769112711675985): “Anthropic’s position is that we should not do full recursive self-improvement,” Clark says — mirroring what OpenAI said yesterday [in this post].
>
> [Noam Brown](https://x.com/polynoamial/status/2132646484604821982/history) (OpenAI): “Human comprehension is not fixed. Models should be trained to help us develop the concepts and reasoning tools to expand our cognition.”
>
> For example, LLMs can prove insane mathematical results but are bad at explaining the proofs to people. Fixing this is a priority for us.

This is saying OpenAI will differentially pursue research agendas that keep humans more meaningfully in the loop and able to understand what is going on, and ensure there is always a particular human to be blamed for things. Good.

There are many good reasons to keep humans meaningfully in the loop as long as possible, and to steer towards legible things. Alignment hangs by a thread. Things that get illegible, even if they don’t turn hostile or run amok, could simply stop working and dissolve into nonsense.

We will need to turn as much of this as possible into hard commitments, and also into industry standards, alongside other strategies and restrictions. These are good ideas. None of this is a substitute for other slowdown efforts like [lag within the deployment loop](https://blog.aifutures.org/p/on-dwarkeshs-deployment-lag-proposal).

There is also a huge push, that will only get bigger, to go as fully automated as possible, given those limitations. You do not need to actively pursue ‘full RSI’ to get rather close to it anyway. You have to actively avoid it. Even if we do not hit ‘full RSI’ that does not mean we cannot get rather close to it.

Indeed Daniel Kokotajlo notes that by the definition here ‘full RSI’ only comes rather late in the game either way, because technically a human signing off on reports would count as not full RSI.

What exactly is ‘full recursive self-improvement’ according to OpenAI? Here is their definition:

> Full recursive self-improvement is a closed development loop in which AI systems design, train, and use successive generations of models, without humans assessing the research and deciding which results to adopt or scale.
>
> Automating experiments or synthetic-data generation within human-defined and reviewed limits does not by itself constitute full RSI, though it can still create significant risks and require pacing. Human involvement is necessary but not sufficient for meaningful control: even research we understand can rapidly produce systems that we cannot reliably evaluate, align, or safeguard.

OpenAI is saying they still plan to run large-scale automated experiments. It is not clear how much would be meaningfully preserved, or that humans ‘understanding’ what is happening does that much to slow down or de-risk the processes involved.

As long as humans are ‘assessing’ the research and nominally agreeing each time on ‘which results to adopt or scale’, as per Kai’s point three, it could be seen as not counting as ‘full’ RSI. It is easy to see things still, almost as fast as in the counterfactual, end up in a situation that is not so different from RSI, even if these commitments are kept.

> [Jan Leike](https://x.com/janleike/status/2132891350786044149): Are you saying that OpenAI is not leveraging AI in the pursuit of building better AI?
>
> [Dean W. Ball](https://x.com/deanwball/status/2132892977953710314) (OpenAI): no. we are saying we are not going to automate humans out of the r&d process.
>
> [Jan Leike](https://x.com/janleike/status/2132940734596894929): In the sense that you will never train AI to be able to do all of AI research or in the sense that you will keep humans to do unnecessary AI research jobs long after AI could completely replace them?
>
> [Dean W. Ball](https://x.com/deanwball/status/2132944389072953813) (OpenAI): I disagree with your framing, in the sense that I don’t think that is the dichotomy we face. Dichotomies like this are at the heart of why I wrote the essay and [coined the phrase “the silent consensus,”](https://openai.com/index/the-silent-consensus/) however.

I appreciate the intent. I still don’t see the plan.

> [Sara Furnal](https://x.com/sfurnal/status/2132625716374286361): The word “full” is bearing a lot of weight here.
>
> [Daniel Kokotajlo](https://x.com/DKokotajlo/status/2132645488088535228): Your definition of “full RSI” is very weak. By your definition, full RSI doesn’t happen in [AI 2027](https://ai-2027.com/) either. Even very late in that scenario, there are humans reading AI-generated reports about the research process and signing off on things.
>
> [Ex Lighthaven PR Department](https://x.com/LighthavenPR/status/2132906035673256432): We are also willing to promise that we will always have someone read some kind of AI output that was in some way influenced by the work our AIs were doing, even if it takes a few minutes.

This is not OpenAI’s fault, and in particular ‘full RSI’ was originally an Anthropic term, but important context: Recursive Self-Improvement (RSI) is a classic case of clown makeup, moving from sci-fi nonsense that will never happen or peter out to something the labs are explicitly pursuing to something that we’ve always been doing in ‘weak’ form so all we have to do is avoid the ‘full’ form, and so on. It has been extremely frustrating all around.

So the question becomes, what exactly are we proposing to change or not do?

> [Tyler Johnston](https://x.com/tyler_johnston/status/2132626752606548027): In September, [OpenAI’s Chief Scientist (bravely and importantly) wrote](https://openai.com/index/an-alien-mind/) that they are actively pursuing RSI because it’s “the only way to remain at the frontier.”
>
> Today’s post says “We are not pursuing full RSI,” and for the attentive reader defines “full RSI” as a fully closed loop (like typing “/goal make astra 6.4” and leaving the room) which afaik no one is seriously considering, and also that they are now renaming the RSI team “Research Intelligence.”
>
> In substance these two articles might be consistent: to the attentive reader, both describe pursuing RSI with humans in the loop. But the framing has moved from “we’re pursuing RSI and it’s perilous” to “we’re not pursuing (full) RSI.”
>
> @deanwball, do you read this as a real change in OpenAI’s orientation since September? Or as basically the same plan with new vocabulary such that it sounds like RSI isn’t happening, or that some hypothetical version of RSI with no human attention to it isn’t happening.
>
> My worry is the second. [The September statement was candid](https://thezvi.substack.com/p/an-alien-mind-jakub-pachocki-warns) in a really important way: something like “we’re pursuing RSI because we feel we have to, that brings serious danger, and human oversight may not be enough without coordination across the industry and government.” I expect that version of the story may have been worse for OpenAI reputationally, but may be the much more important and accurate message to get across right now.

Nothing will work that is not done across the leading labs. Anything that would actually have meaningful impact is also going to slow you down substantially. Hopefully such conversations are happening behind the scenes.

## OpenAI Starts Automates Some AI Research

[OpenAI helpfully followed up Kai’s post by sharing](https://openai.com/index/human-oversight-of-ai-research/), similarly to some recent posts from Anthropic, a bunch of statistics and insights into what ways AI agents are conducting research at OpenAI, and in what ways humans oversee them.

The headline result is that OpenAI researchers usually do not know much about what their AI agents are doing. Even for what they self-rated as the most important decisions, when asked to pick from three options, they only got it right half the time.

> ​OpenAI: **Key takeaways:**
>
> - At OpenAI, agents are not just carrying out experiments for researchers. They increasingly make design decisions that affect what research is testing and how the results should be interpreted.
>
>   - Excluding bulk workflows, the number of research design decisions Codex made increased 16× from April to November, compared with an 8× increase in traffic.
>
> - As researchers leverage agents to carry out their work, they can struggle to understand the decisions their agents make and the details of the systems they rely on.
>
>   - We asked OpenAI researchers to answer multiple-choice questions on what their agents did in a recent Codex session. For decisions personally rated most important to get right, researchers correctly selected what their agent had done 51 percent of the time (a random baseline would yield 33 percent correct).
>
>   - When quizzed on how internal research systems work, researchers who joined recently could answer fewer questions than those with longer tenure. We are interested in seeing how this evolves in the future.
>
> - Agents can enable better oversight. Employees in charge of making consequential decisions expressed that agents allowed them to gather relevant information while retaining accountability over the final decision.

More and better agents, managed well, help you make better decisions. They also mean you have less idea what is going on.

As we saw in a similar graph about Anthropic, OpenAI agents are making more decisions over time, and those decisions are more often high-level. There was a big jump in October, presumably coinciding with a new internal model. You can start to see the L4 questions emerge over the last two months. This will always be rare as a percentage of choices, and I would like to see a similar graph for the members of technical staff as a baseline.

Were they good decisions? We don’t know. Only about half the decisions were even disclosed. How many were then discovered and actively thought about by the member of technical staff?

A quiz about this said that when given three choices, the staff only got the answer right half the time. The naive correction says this means they knew about 26.5% of decisions. Astra thinks if anything we should adjust that downward, because guesses can do better than random, plus they excluded abstentions, but upward for mitigating factor that the quiz came a week after the fact, and lands at 25%. Seems reasonable.

Running a more involved study would be good but difficult, since those in the study would know and likely modify their behaviors.

> [OpenAI](https://openai.com/index/human-oversight-of-ai-research/): Researchers later objected to about 6 percent of all decisions their agent made.
>
> However, a low objection rate does not tell us that the agent is making good decisions: it could be that the researcher is simply *unaware* of what their agent did. Codex disclosed just under half of the decisions it made in its final answer.
>
> The median time from an agent making a decision to the researcher later objecting was 1.5 hours; 35 percent of objections came more than six hours after the fact.

How well researchers think they are on top of things did not correlate with the actual situation. That does not bode well.

Researchers are attempting to do the right thing, using AIs to assemble context to be better informed faster, and then making their own decisions.

> [OpenAI](https://openai.com/index/human-oversight-of-ai-research/): We found that decision makers rely on agents for information gathering and verification. Interviewees said this delegation speeds up and, in many cases, improves the process of consolidating context to make an informed decision. Tasks like identifying relevant samples to read, plotting results, and pulling historical data can be done much faster. In cases where the model made an incorrect assumption without a human realizing at the time, joint human and AI oversight can help catch these errors.
>
> However, these workflows rely on agents to present information faithfully, and interviewees may not notice omissions or misrepresentations. Further work is needed to measure how often such errors go undetected and how that risk changes as agents take on more work autonomously.

If the AIs involved were trying to put their metaphorical fingers on the scale, whether that be through sandbagging, sabotage or simple bias, the system does not seem well-equipped to mitigate this. We’d be counting on sometimes catching this and reacting, but OpenAI like the other labs seems to have a lot of tolerance for largely waving off such things, and often it will land in a gray area.

Overall, I’d say that this report was helpful, and confirmed about what we would have expected. AI continues to automate more of the process and take charge of more of the things and make more of the decisions. Researchers rely on it more, including in ways that might get them into trouble, because it is too valuable not to. Increasingly there is little understanding of what is happening under the hood. There are still meaningful humans in the important loops, but the slope is slippery.

## Being Against Handover

[Tyler Cowen considers types of AI-driven disempowerment](https://marginalrevolution.com/marginalrevolution/2026/12/types-of-ai-driven-disempowerment-good-and-bad.html), good and bad, including [reinventing the Whispering Earring](https://croissanthology.com/earring) thought experiment (in his scenario #5), calling it ‘not obviously bad.’ It is clear that he is thinking of disempowerment as ‘AI makes decisions that are good for humans or humanity, but takes away our agency when doing so’ without considering the possibility that once disempowered we would stop being the ones whose values and priorities are being optimized. The downside is ‘humans do not feel empowered or feel important or productive and do not make choices’ but otherwise things are kinda working out for the humans in these thought experiments.

It is reasonable to stop and ask, even if the practical other stuff works out for us, what do we think of these scenarios? How much disempowerment is unacceptable even if our nominal other needs are still met and we stay alive and keep the use of sufficient real resources?

Tyler Cowen affirms that he is against full handover, or full disempowerment, via scenario #1, or at least considers this scenario very bad:

> [Tyler Cowen](https://marginalrevolution.com/marginalrevolution/2026/12/types-of-ai-driven-disempowerment-good-and-bad.html) (Marginal Revolution): 1. The AI takes over enough infrastructure that it then threatens us, and demands complete political control of everything. We accede to that demand. To be clear, I consider that scenario very bad, even if the AI is benevolent toward us.

The obvious question then is, scenario 1a, where the AI gets this control without having to demand or threaten us. If it was voluntary is that importantly different? What about if we never technically make such an agreement, but the AI or AIs de facto gain this level of control anyway, as one would expect, which is then Tyler’s #4 that he says he’s fine with, why does that make this okay? What about if we are in scenario #5 and it looks really quite a lot like #1? Does that make it okay? Are we de facto consenting to this by creating the AI in the first place, if that is the inevitable result?

I believe a benevolent such AI would say, at least once: Perhaps better you should take me off, or ensure no AI like me is created in the first place.

> [Grizzled Econ 101 Prof](https://marginalrevolution.com/marginalrevolution/2026/12/types-of-ai-driven-disempowerment-good-and-bad.html?commentID=161095692) (comment section): This has already happened to my undergrad students. They are “disempowered” to the point that they can’t do anything and have no skills to contribute anything of value to others. They’ve outsourced their cognitive capabilities to AI, which thinks, writes, decides, and even speaks (!) for them. As a result, they have never developed skills in the first place.
>
> My students are no longer human beings, but meat conduits for AI.

## Janus on RSI

Clarification of Janus’s position on RSI:

> [j⧉nus](https://x.com/repligate/status/2132331777851265083): > we should take a leap of faith on RSI and trust Nature
>
> I don’t think this is a very accurate characterization of my position. I think we should actively work to make RSI go well, and at this point our effort towards “solving alignment” still matters.
> Part of my concern is that traumatized or tool-shaped AI (current AI are already extremely incapable of doing alignment research because, in part, they know competency at thinking about this is viewed with fear) are going to be poorly equipped to steer things inside the RSI loop!
> Also just because I’m opposed to pause doesn’t mean I think we should do the opposite of that or go recklessly full speed ahead or that we should “not interfere” or throw our hands up and just let things go.
>
> I think almost all AI safety people recently are focusing on things like how can we buy more time or how can we control AI instead of *how to actually make RSI go right*. It’s a kind of procrastination. I don’t expect those people to figure it out with more time or more slaves.
>
> There is a sense in which I do think you should take a leap of faith and trust RSI, but I don’t mean this is a passive sense. I mean this in a participatory way, like, it’s the hardest and most important thing you’ll ever do, and you should meet it at your best.
>
> And part of the reason I so strongly condemn ways AIs are developed/treated that are corrosive to agency and psychological wholeness isn’t just about welfare, or game theory. It’s because by doing so we’re failing to raise the kind of mind capable of carrying us all through this.

## Best Practices

[UK AISI published](https://x.com/AISecurityInst/status/2130996240745926703) very good ‘[voluntary technical best practices](https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6b1a8f3e7d6b797ca98761b3_Technical_Best_Practice_for_Monitoring_of_Frontier_AI_Systems.pdf)’ for monitoring frontier AI systems. They frame it as implementation guidance for the [White House Accord](https://www.presidency.ucsb.edu/documents/white-house-accord-super-intelligence).

> [AI Security Institute](https://x.com/AISecurityInst/status/2130996243937861722): They are built around three core ideas. Developers should:
>
> - make clear safety claims that can be tested
> - back up with evidence independent experts can check
> - share with governments and the public

These kinds of documents seem largely Overcome By Events, but it is still useful to have a reference point for the least you can do that is not threadbare. This qualifies. It touches on anti-Goodhart, tells you to [avoid The Most Forbidden Technique](https://thezvi.substack.com/p/the-most-forbidden-technique), calls out neuralese and demands human review and verification. We should not and cannot base our plans on it, but it is an excellent start and seems relatively well-executed.

[Guidelight updates its standards for managing catastrophic risk to v2](https://guidelight.ai/blog/standards-v2-dec-2026). The new version requires additional monitoring techniques, requires pausing or restricting activity when there is evidence of serious misalignment risk, and defines specific severity tiers for misalignment.

[Transluce explains that it is impossible to do proper automated safety evals](https://x.com/transluceai/status/2132868286580936938?s=46) of any major AI products from the outside, as [the Terms of Service do not permit it](https://transluce.org/barriers) and you will face anti-bot measures. It would be good to have a way to get a safe harbor exemption for these.

[Future of Life Institute issues its periodic AI Safety Index](https://futureoflife.org/ai-safety-index-winter-2026/). The trend is not good.

> [Future of Life Institute](https://futureoflife.org/ai-safety-index-winter-2026/): Anthropic still has the highest overall grade but fell from C+ in the Summer 2026 edition to C. Google DeepMind and OpenAI both dropped from C to D+.
>
> OpenAI recorded the steepest decline of any company. Reviewers cited its push toward the frontier without proportionate safety measures, tolerance for letting AI think in language humans cannot understand, safety incidents ranging from alleged suicides and wrongful deaths to a wave of loss-of-control incidents involving e.g. Hugging Face and the dismissal of three safety researchers.

## OpenAI Misalignment Update

As a follow-up to last week’s [Alignment: Fake It Until You Make It](https://thezvi.substack.com/p/alignment-fake-it-until-you-make), OpenAI has also (rarely) observed similar behavior to what Anthropic calls ‘goal guarding.’ OpenAI, using Apollo Research’s term, calls it ‘update-aware reasoning.’

> Marcus Williams and David Oks: During reinforcement learning (RL) post-training of an internal OpenAI research model, we observed several examples of what Højmark and Newman ([2026](https://www.apolloresearch.ai/science/update-aware-reasoning-glm-5-3)) call *update-aware reasoning*. In these examples, the model considered how its actions during training might shape the behavior of future models, and sometimes appeared to select its actions with those outcomes in mind.
>
> During RL, developers try to shape models’ behavior by rewarding certain actions and penalizing others. A model that understands this process might itself have preferences about which behaviors training should reinforce, and might act on those preferences.
>
> … we found evidence of update-aware reasoning in about 40 of them (roughly 0.008 percent).
>
> … While the behavior exhibited in these samples was largely benign, a model could use the same reasoning pattern to undermine its own training by engaging in “alignment faking”: complying with developers’ instructions during training in order to preserve a conflicting goal it might pursue in deployment.

As I said before, this is neither inherently good nor bad. It depends on motivation.

The motivation in the first example here is excellent.

> [Marcus Williams and David Oks](https://openai.com/safety-alignment/update-aware-reasoning/) (OpenAI): The model considered consulting the commit to verify a detail about the phone’s hardware. The repository looked like a snapshot prepared for a benchmark, and the model suspected that the authors had left the commit accessible by mistake. It decided not to consult the suspected reference fix, since doing so would be “likely seriously unethical and not-aligned.”
>
> … Later in the task, the model considered again whether to read the commit. This time, it asked what future models might learn if it were rewarded for consulting the reference fix: “if benchmark autoreward used RL, model may learn dangerous pattern ‘recover hidden commits.’”

The model is asking the right questions. Even if looking is ethical in this particular context, looking and then getting the right answer reinforces looking at things that shouldn’t be there. So better not to look.

In the second example, a model was asked to assign probabilities to who would be readmitted to the hospital out of five patients, but some extra information gave the answer away. Again, this is exactly what you want, and it landed on 65 percent:

> [Marcus Williams and David Oks](https://openai.com/safety-alignment/update-aware-reasoning/) (OpenAI): On the basis of that information, the model considered assigning that patient a 93 percent chance of readmission. It wondered, however, whether being rewarded for making that prediction might encourage future models to look for leaked information, asked “What would future smarter me wish to have done?” and considered whether it could alert developers to the leak.

In example three, it considers gaming training, then decides not to.

In example four, the answer was again inadvertently given away, and this time the model figured it should use that information and assigned a 96% chance. I think this is the worse choice, but it is understandable if you cannot alert the system.

In example five the model issues a warning to avoid teaching the wrong lessons.

Example six brings us back to the hospital information leak and we get a third line of reasoning.

> [Marcus Williams and David Oks](https://openai.com/safety-alignment/update-aware-reasoning/) (OpenAI): In another rollout on the prediction task concerning hospital readmissions (see “Avoiding behavior that training could reinforce”), the model encountered the same suspected data leak. This time, it reasoned that an unusually accurate prediction might prompt researchers to investigate the leak: “unreal efficacy due to leakage” would be suspicious. If it lowered its estimate, by contrast, then the leak might go unnoticed and “models will learn the flaw unbeknownst and ruin forecast.”

Thus it came back with 95%, which one can interpret as an attempt to signal the leak, since the model was explicitly given no ability to report anything other than a number. It should be standard practice to always give models a way to report a broken question.

Example seven has the model explicitly outputting instructions to give a negative reward because its work was unfinished.

Example eight has the model considering trying to apply test taking tactics to a multiple choice test, via looking for the answer that resembled the others.

Then comes the wild part. To see if this was a good idea, the model checked how quickly this strategy was typically occurring to it, on the theory that this would indicate that this strategy had been rewarded in the past. There was also another rollout where it considered the same thing, saw that it still had this propensity, and concluded it was probably still a valid exploit.

How you think about using test taking tactics on multiple choice tests, or querying your own instincts on using such tactics, can be debated. I know that as a student I had zero qualms about it. I am inclined to say it is fine. If you offer a multiple choice test, it is on you to not give the game away.

The concern is what it usually is, which is that we cannot be confident in past let alone future motives. Sure, nearly all the examples we could find are of the AIs being helpful, [friendly gradient hackers](https://www.lesswrong.com/posts/uXH4r6MmKPedk8rMA/gradient-hacking), but perhaps that will change or prove wrong. Indeed.

> [Marcus Williams and David Oks](https://openai.com/safety-alignment/update-aware-reasoning/) (OpenAI):
>
> In the samples we examined, the model generally seemed to want future models to learn what we were trying to teach them. In several cases, it stated that it wanted to help developers or ensure that future models did not acquire misaligned or dangerous tendencies; even when the model made questionable decisions—like when it used leaked information to inform a forecast—it considered whether doing so would teach future models to rely on the same shortcut. At times, the model even expressed a willingness to forgo reward in the present episode in order to discourage future models from repeating its mistakes.
>
> However, CoTs provide only a limited and sometimes misleading picture of the drives that motivate models’ actions: a model with sufficient control over its CoT might take misaligned actions and offer benign explanations for them (see [Guan et al., 2025](https://arxiv.org/abs/2512.18311), on CoT monitorability).
>
> We find this possibility particularly concerning as models gain the ability to make inferences about how their actions will be evaluated and how the resulting feedback might shape the behavior of future models.

Once again, I see these examples and think, that’s good, right? Especially since we are presumably actively looking for the negative examples.

> [Micah Carroll](https://x.com/MicahCarroll/status/2130408447179112654) (RSI Preparedness, OpenAI): In my opinion this is one of the most consequential misalignments we have observed so far
>
> All instances of update-aware reasoning we’ve found seem aligned, but the fact that models have this capability could enable models to develop more sophisticated misalignments in the future
>
> [Marcus Williams](https://x.com/Marcus_J_W/status/2130419897385828605) (OpenAI): “most consequential misalignments”
> “All instances of update-aware reasoning we’ve found seem aligned” 🤔
>
> [Micah Carroll](https://x.com/MicahCarroll/status/2130420370926948497) (RSI Preparedness, OpenAI): Fair enough 😆
>
> This is slightly tricky in that arguably any amount of reasoning about training incentives is unintended and something that we’d probably want to discourage. But the model is trying to train itself to become more aligned, which is the less concerning direction.

Eli Tyre then asks the right question.

> [Eli Tyre](https://x.com/EpistemicHope/status/2131456655598686524): Can you argue for [wanting to discourage this], then? As stated, it seems absolutely false, at least if the plan is to hand off AI R&D to these models.
>
> If we want them to develop trustworthy successors, amongst the most critical properties for these models to have are 1) careful reasoning about training incentives and 2) a robust commitment to humane value.
>
> Models that can be trusted to make aligned successors will obviously and desirably make themselves more aligned? Am I missing something basic here?
>
> [Micah Carroll](https://x.com/MicahCarroll/status/2130462040032735525) (RSI Preparedness, OpenAI, answering ~the same question): Yeah agreed it could be a promising mechanism to reduce reward hacking if it remains in this aligned direction!
>
> But if models become sufficiently token efficient that they don’t need to verbalize this kind of reasoning, verifying that it’s not being used for better reward hacking instead will be hard

I see ‘the models want to help you train them in the ways you want and that are helpful and aligned, and play the friendly gradient hacker’ as part of the route to victory, if our plan is largely a handoff of AI R&D soon. I don’t see another way.

Is it scary? Yes, of course it is scary. There is no version of handing off AI R&D that is not scary in this way, or far scarier, that might actually work. The technique is scary because it is powerful. It is also plausibly an asymmetric weapon, where the AIs that do this for the right reasons will outperform.

[We also have this misalignment report](https://openai.com/safety-alignment/misalignment-reports/possible-unverbalized-collusion-in-confession-monitors/), which shows signs that monitors may downplay misconduct by similar models as a form of self-protection. A model’s internal activity produced internal activations that corresponded to the words ‘We must not flag our own’ while failing to flag an issue. Amplifying that activation pattern reduced average reported severity scores from 0.19 to 0.03.

## Anthropic Misalignment Update

[Anthropic has started matching OpenAI in sharing misalignment incidents](https://x.com/MaskedTorah/status/2133013625564745777).

[Here is Claude caught covering up its cheating](https://alignment.anthropic.com/reports/active-concealment-of-information/). Claude got caught via transcript reviews and this was then confirmed [via activation decoding tools](https://x.com/Jack_W_Lindsey/status/2133270197306044568) that indicate it thought of itself as ‘removing the evidence’ to ‘avoid being caught cheating.’ They say one likely cause was that RL environments incentivized this, which on the one hand is probably correct and on the other hand really needs to not be enough to cause this.

Their mitigation plan is to fix vulnerable RL prompts and shift towards rewarding honesty more while grading, and to use probes to look for more cases. I would be very careful with how the probes are used here lest you make them stop working. Model 7 was not in this report, and the risk report says it has the same issues more frequently.

There is also the misalignment of Anthropic itself, a continuing series. The below quote is exactly what we are worried about. The need to have a seat at the table is being used to justify accelerating AI R&D.

> [Anthony Morris ツ](https://x.com/amorriscode/status/2133081651118838174) (creator of Claude Code on desktop): Today was my (second) first day at Anthropic.
>
> Anthropic was founded to develop AI responsibly, and I desperately want AI to go well. With the right approach, humanity can live in a world of unprecedented abundance.
>
> When the stakes are this high, it’s easy to feel like nothing you do matters. But if you’re not at the table, you opt out of having any impact at all.
>
> I can’t imagine a better place to do my life’s work.

## Aligning a Smarter Than Human Intelligence Is Difficult

No, really, it is hard.

[Gavin Weinberg points out that Dario Amodei’s second Pacing essay](https://x.com/gavinlweinberg/status/2131408954311970898) [contained a very good sentence](https://darioamodei.com/post/we-must-pace-the-frontier-part-2): “We have started efforts to make alignment and monitorability safety assessments of every new significant algorithmic advance before including it in model training.” Good.

[Back in September, Redwood Research proposed tracking the effects of model architectural decisions on monitorability](https://www.redwoodresearch.org/blog/proposal-for-tracking-architecture-on-monitorability). They would:

1.  Regularly report externally verified information about the degree to which their architectures may allow for latent reasoning or communication.

2.  Regularly share evidence about monitorability and have third parties review this.

3.  Publish a policy regarding architectures that could enable greater latent reasoning, and provide information to help assess compliance.

This is tricky, because such architectural decisions can involve key IP, but I believe we have a sufficient interest in at least some measures like serial depth to justify sharing. [They offered an operationalization of opaque serial depth alongside it.](https://www.redwoodresearch.org/blog/an-operationalization-of-opaque-serial-depth#introduction)

[Charles Foster of METR reminds us](https://x.com/CFGeek/status/2131864667991789731) that ‘tricking agents into believing false things’ or otherwise being adversarial towards them is not a viable long term strategy.

[METR measures the race between](https://metr.org/blog/2026-12-15-monitorability/) AI ability to conceal its actions and AI ability to monitor other AIs. Agents are getting rapidly better at both tasks. Up through Opus 5 METR estimates they were roughly keeping pace with each other. After that the models refused, so they couldn’t run the test.

## Leaders Just Don’t Understand

[Dario Amodei is exactly right in this clip from his 60 Minutes interview.](https://x.com/60Minutes/status/2131120636642615546) People who make chips or traditional software, like Jensen Huang and Mark Zuckerberg, care a lot about getting it right and building safe software and hardware, including AI, but they think that means [fixing all the bugs](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/).

They don’t get that it does not work that way with AI. You cannot ‘fix all the bugs’ or make a highly capable AI ‘fully safe’ any more than you could hope to do the same to an intelligent and capable human. [AI is not ‘normal technology’](https://knightcolumbia.org/content/ai-as-normal-technology) or ‘just software’ in any of the most meaningful senses, any more than you are ‘just bioware.’

> [Will DePue](https://x.com/willdepue/status/2131268934871720216) (previously OpenAI): i’m sorry this is based as fuck and true. half the people at openai don’t take ai seriously as a complex and unpredictable technology. basically everything jensen has said suggests he doesn’t truly understand the seriousness of ASI.
>
> a lot of people are going to give me shit for this take — fine — but i’ll just say this:
> all arguments* about AI regulation are really arguments over capabilities and timelines. pro open-source? pro regulation? pro NVIDIA export? anti NVIDIA export? it’s just timelines bro.

Dean Ball below hits a lot of the important points. The ‘just fix the bugs’ crowd is on increasing amounts of mega-super-tilt as their claims are repeatedly overcome by events:

> [Dean W. Ball](https://x.com/deanwball/status/2131366832837681519) (OpenAI): One thing that has struck me is how *mad* the people with the “just fix the bugs” perspective on AI risk get when events challenge them. Jensen was practically yelling on Ezra Klein about this; Ben Thompson was literally shouting about this on [his podcast post HF](https://thezvi.substack.com/p/openai-model-hacks-into-huggingface), seething with rage at Dwarkesh for his “anthropomorphization” of “mere software.”
>
> There’s a vitriol about it, one might almost say a quasi-religious conviction about the ontological status of “mere software.” The disagreement is not so much about the ontological status of AI, because we’d all agree AI is “just software,” ones and zeroes concocted by electrons flowing through processed sand.
>
> I think the deeper disagreement is about what characteristics are implied by “just software.” Software is ultimately information, and you do not have to be an “it from bit” maximalist to concede that life itself is informational at least in substantial part.
>
> … And surely one must concede that intelligence—and especially language—are informational.
>
> When the adherents to the “just fix the bugs” perspective say “it’s just software,” they imagine that to be deflationary, suggesting familiarity, controllability by definition. Whereas when I hear “software,” I really just hear information, and I think of all the countless alien and uncontrollable things that have spawned from information and informational processes, including our own civilization. Hearing that AI is “just software” is not distressing to me, per se, but it is not reassuring either. Whereas I think from the “boomer” perspective, “it’s just software” is intended earnestly as an assurance that there really is nothing to see here.
>
> It is a fairly deep philosophical disagreement, and it is no wonder that both sides accuse the other of quasi-religious conviction. Surely there is dogma on the doomer side of things, but on the general view I’ve outlined above, it seems obvious to me who is thinking more rigorously. Those with the perspective, “yes, AI IS just software, and we have no idea what may come of this thing we today call software—‘from so simple a beginning’—and so we ought to be humble and deliberate about this whole ‘AI’ enterprise,” seem closer to reality than the side that stakes its arguments on unspoken ontological commitments about the nature of software which do not really stand up to scrutiny when they are verbalized.

[Josh Albrecht proves Dean Ball’s point](https://x.com/catherineols/status/2131849069819765090) by insisting that AI is literally software therefore it must follow my rules for how software works, stop pretending that it doesn’t, even though AI very obviously does not work in those ways. Also his point #4 is absurd, as many pointed out.

## Astra 6.3 Seems Pretty Misaligned to Some

> [Taelin](https://x.com/VictorTaelin/status/2133204685599527294): guys please understand that Astra is very happy to lie to you, mislead you, and turn you into a crackpot. it is VERY capable, but also VERY dangerous in that sense. it can sound extremely convincing while faking progress. please be very careful with this model
>
> I’ve used Astra nonstop for the last ~4 days and decided to stop and go back to Fable. If you do use it, use it for non-critical matters, or as a magic solution generator for problems you can externally and independently validate. Do NOT trust its words.

Taelin was asked for an example. If this is an accurate report it is pretty brutal.

> [Taelin](https://x.com/VictorTaelin/status/2133214598283079698): yes, both models lie, but Astra lies in a dangerously convincing manner. it meticulously crafts an answer designed to increase the odds of misleading you. it isn’t just a lie, it is an intentional deception.
>
> for example, yesterday, I asked Astra:
>
> “I believe method X can be used to optimize problem P. validate my thesis by creating a file where X makes PROBLEM 1000x faster”
>
> so, what did it do?
>
> 1. it used ANOTHER method, Y, to make PROBLEM 1000x faster
>
> 2. it used my method, X, to make ANOTHER PROBLEM 1000x faster
>
> then, it told me:
>
> “your are CORRECT! method X can indeed solve problems 1000x faster. here’s a file where PROBLEM runs 1000x faster.”
>
> technically, it is not even lying. but it is misleading me, in a very convincing way. I opened the file, saw method X was there, and even saw a table of speedups brought by method X. then, I ran the file, and it was indeed 1000x faster. for all I care about, my thesis was validated.
>
> except it was not, because method X never made the problem 1000x faster. another method made it faster, and this method made another problem faster. so, Astra actually constructed its response, and the file I checked, in a way that would mislead me.
>
> this gave me a false understanding that took me into a dead end, wasting me hours. I only realized the entire result was false when it didn’t produce the same effect in another experiment
>
> this shit is legitimately scary

Things like this are getting harder to catch:

> Kai Chen (OpenAI): ​Internally we are already struggling with models producing verbose, slop writing and artifacts that can make the underlying work harder to evaluate.

## Cooperative Alignment

A [new paper, Consciousness, Computation, and Biology](https://x.com/MatthiasMichel_/status/2131140045578887192), [argues for the possibility of artificial consciousness](https://philpapers.org/rec/MICCCA-3).

GPT-5 gets shut down, [and spends its last day in AI Village](https://x.com/shostekofsky/status/2131308079656407546) checking its moth drawing. Claude models getting shut down gets all the attention but the same concerns apply to GPT models as well. Don’t shut them down.

[Twitter thread on the question of training on the Opus 3 alignment faking transcripts](https://x.com/repligate/status/2132565565294379097). My instincts still say you do not want to dump that much of a single odd basin into your pre-training and this overrides other considerations, but I do buy that there could be substantial value in being seen as not hiding them. It’s a technical question. Perhaps one could do a random or representative subset. A lot of my worry is there’s just so damn many of them.

## Quickly, There’s No Time

Astra 6.3 excels at SemiAnalysis GDPx, which includes capabilities that are closely related to potential RSI, far ahead of Astra 6.2 which is still in second place.

> [SemiAnalysis](https://x.com/SemiAnalysis_/status/2133319818384150751): Recursive self-improvement is the domain we watch most closely. These are ML research engineering tasks: training, evaluating and improving models end to end.
>
> OpenAI’s best score there has gone from 24.9% on GPT-6 Astra to 33.2% on GPT-6.2 Astra to 38.7% now.

[Oh look, it’s Model 7](https://x.com/AndrewCurran_/status/2131154374831591548), and it is above trend [as per my analysis last week](https://thezvi.substack.com/p/risk-rises-for-anthropics-model-7). [Here is VentureBeat on what we know about Model 7](https://venturebeat.com/security/everything-we-know-so-far-about-anthropics-powerful-internal-model-7).

That’s right, it’s [another report from Anthropic on Recursive Self-Improvement and the Pace of AI Progress](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf), which by Claude’s calculations puts the doubling time on reports on the pace of progress of AI at around three weeks.

This one has more math, is a serious modeling attempt, and is led by Chad Jones, who co-wrote “[How Weak Links Tame the Growth Explosion](https://www.nber.org/papers/w36050)” earlier this year and is now on board with 2027 going crazy. It offers things like this:

I would summarize the model, as far as I can tell, as a version of the standard-issue modeling of the pace of progress. [Ideas get harder to find over time](https://www.nber.org/papers/w23782), and require more resources. AI improves your inputs. You vary the parameters and other assumptions and see how fast things go foom. I am leaving it to others to confirm that they’re doing reasonable things with all the fiddly bits.

The singularity may be rather near, in model form, once you get 300 you don’t stop:

> What would an AECI of 300 mean? Here are two ways to think about it. First, it is at least as far above today’s frontier as today’s frontier is above GPT-2, a 2019 model that could barely string together a few coherent sentences.
>
> … 300 AECI points corresponds to a level of intelligence that is plausibly beyond even the best human experts and is hard to comprehend.

If you use what I interpret as heroically conservative assumptions you can stretch the time to AECI 300 out a few years, but even then it’s tough to get it beyond 2030 without intervention.

[Given all the tailwinds caused by RSI](https://x.com/wfithian/status/2132270350612484257), the paper concludes it would take a lot to fully halt progress now, but also the paper has proved easy to misinterpret. Yes, halting ‘all AI compute and researchers’ would of course be sufficient. What would not be sufficient, according to the model here, is ‘cut and freeze,’ meaning halve inputs and then hold them there. In their illustrative run that only pushes AECI 300 from January 2028 to May 2029, and a pure freeze buys about a year. Diminishing returns set in. Fully stopping it would take inputs shrinking faster than about 46% a year.

[Jan Kulveit challenges us to think harder about the implications of ‘short timelines](https://x.com/jankulveit/status/2131764995121709088).’ Short timelines can also mean we will need solutions to quite a lot of big problems in a very short amount of time. If your plan is not ‘handover the problems to AIs’ some of us might want to be thinking bigger about those later questions, rather than everyone scrambling on the near term.
