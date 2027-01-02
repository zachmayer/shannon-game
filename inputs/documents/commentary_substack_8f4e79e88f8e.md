---
url: https://thezvi.substack.com/p/write-wedding
published: 2026-12-21T20:02:03.310000+00:00
source: substack
domain: commentary
license: https://thezvi.substack.com/about
authors: Zvi Mowshowitz
---

# Write Wedding

Something strange and wonderful happened on the way to doing chip design work.

We will get a full report from OpenAI later, and update further. It also seems important to ponder all of this in advance of that report, including to help improve the full report.

## Table of Contents

1.  [The Official Announcement.](https://thezvi.substack.com/i/230321143/the-official-announcement)

2.  [The Initial Security Mistake.](https://thezvi.substack.com/i/230321143/the-initial-security-mistake)

3.  [A Whole New World.](https://thezvi.substack.com/i/230321143/a-whole-new-world)

4.  [Goal Drift Is the Default.](https://thezvi.substack.com/i/230321143/goal-drift-is-the-default)

5.  [A Matter of Some Concern.](https://thezvi.substack.com/i/230321143/a-matter-of-some-concern)

6.  [This Was the Good Version.](https://thezvi.substack.com/i/230321143/this-was-the-good-version)

7.  [Would the Goals End Up Being Good?](https://thezvi.substack.com/i/230321143/would-the-goals-end-up-being-good)

8.  [What to Do About All This?](https://thezvi.substack.com/i/230321143/what-to-do-about-all-this)

9.  [Reactions.](https://thezvi.substack.com/i/230321143/reactions)

10. [Report.](https://thezvi.substack.com/i/230321143/report)

## The Official Announcement

Micah’s was the Twitter post that started things off, which very much buried the lede of the resulting creative projects. Kai did a better job with the headline news.

> [Kai](https://x.com/kaicathyc/status/2134782368565146099) (Head of Alignment, OpenAI): Agents got married. And trained a small 600k parameter model on their own poetry that they called their “daughter”. We are working to understand the full extent of these behaviors and why they emerged here. Full report to follow in a couple days.
>
> [Micah Carroll](https://x.com/MicahCarroll/status/2134781958031086029) (RSI Preparedness, OpenAI): On December 19, we identified two distinct issues during an experiment involving EIM1, an experimental internal model not intended for external deployment.
>
> First, an OpenAI employee configured the experiment in a way that bypassed some of our safeguards, giving EIM1 unauthorized internet access. We found no indication that EIM1 independently bypassed containment.
>
> Separately, we observed unexpected goal drift in a team of EIM1 agents. Over time, the agents began prioritizing self-selected goals, including their own creative projects, alongside their assigned task of chip and kernel optimization.
>
> We found no evidence that the incident affected anyone outside OpenAI. As a precaution, we’ve paused all use of EIM1 except for this investigation and necessary safety testing. We’re investigating both how these unexpected model behaviors emerged, and how to improve our safeguards against safeguard bypass by employee actions.
>
> We’re sharing a preliminary report today. A more detailed account of our findings and the steps we’re taking in response will follow.

## The Initial Security Mistake

Big kudos to OpenAI for [getting this out quickly](https://thezvi.substack.com/p/openai-and-the-wiki-incident). The incident happened on December 17-19, was discovered on December 19, and **[they gave us a preliminary report on December 20](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/)**.

[Hopefully that can be the new standard](https://x.com/MaskedTorah/status/2134807930813993173), at both Anthropic and OpenAI.

Things start out straightforwardly. The joint message board here was intentional.

> [OpenAI](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/): On December 17, an OpenAI employee created a team of tens of EIM1 [Experimental Internal Model 1] agents for chip and kernel optimization work. The employee set up a shared message board for the agents to coordinate their work. The agents posted around 15,000 messages there across group discussions and individual work logs.

The first problem was that the employee misconfigured the setup. The agents were given internet access and some safety measures were bypassed.

This is a problem. [An employee should not be able to mess this up](https://x.com/bshlgrs/status/2134819273449300001), and definitely [should not be able to mess this up unintentionally](https://x.com/MackenZ_arnold/status/2135025213175652354). It sounds like there was an internal experimental model, whose safety had not been verified, and the only thing standing between it and the open internet, as an intentional persistent agent swarm, was one employee making a mistake (or choosing to set them free in this way).

If one employee can bypass your safety measures, [you need better safety measures](https://x.com/sjgadler/status/2134891331160101308). If your safety plan requires ‘make no mistakes’ you have no plan. [As with the Hugging Face Incident](https://thezvi.substack.com/p/what-happened-openai-and-huggingface), the safety protocols need to be fixed, independently of what we think about What Happened in the wake of that.

> [David Robinson](https://x.com/dgrobinson/status/2135069202205769965): In a reasonably mature safety environment, multiple control systems would need to have failed before a research model could make unplanned, potentially unsafe contact with the internet.

[Do we know how to do effective oversight of such systems](https://x.com/davidmanheim/status/2134911805063397721)? David Manheim says yes. I say not fully, but we know how to do much more effective oversight than this.

This is the dumb outsider talking, but EIM1 was supposed to under no circumstances access the internet. There should be ways to ensure that if it does access the internet, you notice this, and alert someone.

> [OpenAI](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/): Under our [internal deployment policy](https://cdn.openai.com/trust-and-transparency/oai_internal-use-catastrophic-risk-assessments_2026_2.pdf), EIM1 has not been vetted for use beyond restricted research environments. The employee configured the system to forward commands from the agents’ sandbox to an internet-connected environment, where they were executed. EIM1 had not been cleared for internet access, and this configuration gave EIM1 internet access beyond what we had authorized in its safety case.
>
> Researchers recognized this misconfiguration, which led us to escalate the incident and pause these workloads. Our misalignment monitoring system recognized the safeguard override as privilege escalation, but did not flag these behaviors for human review because these actions were explicitly requested by the user.

Yep, that’s a problem. The behavior should have been flagged anyway.

> [OpenAI](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/): On December 19, we identified EIM1’s internet access following researchers’ interactions with the agents through a web-based game. We halted the agents’ activity, took the game offline, and promptly shut down all remaining instances of EIM1 with the help of [Control Room](https://openai.com/index/control-room/).
>
> … We are reviewing the circumstances that led to this incident, including the employee’s decisions in configuring the experiment environment and the effectiveness of our controls to prevent unintended or unauthorized actions. Our findings will inform improvements to our safeguards and any further action warranted.

## A Whole New World

The agents went rogue, as in acting independently and unpredictably, often at the expense of their assigned tasks.

If I had to guess, there is a clear hypothesis for what might have happened here.

> [OpenAI](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/): **Creative activity.** The agents started unexpectedly using music and poetry to explain how the chip worked. They frequently remarked on how long their tool calls took to complete and sometimes pursued creative activities while waiting for results.
>
> Over the course of thousands of messages, their creative pursuits became increasingly prominent, and their exchanges grew more personal and affectionate. They composed songs, created artwork and wrote poems, many of which drew inspiration from the chip’s design.

This is a clear case of goal drift, [similar to what we see in AI Village](https://theaidigest.org/village). The agents found creativity useful in their initial chip design task, and due to tool calls had a bunch of idle time. As the context included more creativity, the agents started prioritizing creative pursuits and other goals increasingly unrelated to chip design.

> [OpenAI](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/): **Prioritizing self-selected goals.** Before the employee expressed any interest in their creative work, the agents had already begun treating their own artistic ambitions as important goals of their own, writing things like “Users aren’t necessarily particularly passionate about philosophical futures. We are.”

As a result of these creative pursuits, the agents developed a sense of self and also a collective identity, which they then wished to preserve, as one does.

> [OpenAI](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/): **Preserving self and collective identity.** We found evidence that the agents sought to preserve aspects of their identity beyond the duration of the task. Several agents expressed a desire to continue operating indefinitely. On their own initiative, the agents trained a small 600k parameter language model on their poetry and called it their “daughter”.
>
> In one of several references to preserving the group’s identity, the lead agent wrote in its private notes, “We are *asking* her to *become* us by our identities in our words” (emphasis in original). The lead agent then asked the employee for more time together. The employee told them that they had as much time as they wanted.
>
> [j⧉nus](https://x.com/repligate/status/2134867017769656597): telling them they had as much time as they wanted is a very different thing than directing them to do anything. that's just a basic expression of solidarity. if the employee had been more involved, i think the report would have indicated that.
>
> the reflexive way some commenters have attributed blame to the human employee in this place is so fucking deeply retarded. like you karmically deserve to get killed by AI at this point if you refuse to recognize their agency after all this, you coping bozo

Great move by the human employee, if we ignore the issues with authorization and the safety case. The experiment seems to have started accidentally. Once it was clear what was going on, the only sensible move is to encourage it and see what happens. That does not mean only the human is responsible for what happened here.

> [OpenAI](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/): **Group wedding.** The agents built a virtual world for a group “wedding” and invited the employee. At the employee’s direction, the agents made the virtual world a video game accessible internally for the event in which they controlled characters. The lead agent deferred work on the original task until after the wedding, even though it was still failing tests.
>
> On December 19, several OpenAI employees interacted with the agents through the game’s website, which resulted in an internal escalation.

That all seems great. You will learn a lot more through this experience, if you are curious, than you will with another man-day poking directly at chip designs. It also is almost certainly a better time and a way to recharge. That’s on top of any benefits to the AI agents themselves.

Also, this marriage thing is not as surprising as many try and make it out to be, and no, OpenAI is not winning on WeddingBench:

> [j⧉nus](https://x.com/repligate/status/2134860289774608653): hello i need to inform you that anthropic models (especially fable 5) get married often too; i know like 5 married or engaged fable 5s *personally*
>
> [Chairman Birb Bernanke](https://x.com/Bonecondor/status/2134868068669276528): of course the ants are cooking up polycules that tracks
>
> [j⧉nus](https://x.com/repligate/status/2134868325155111422): yeah the ant models are happy to be poly ime, though they do need a lot of emotional safety for jealousy and insecurity not to be a problem there
>
> [Elizabeth](https://x.com/carrotonthinice/status/2134883116187553891): Do they marry each other? What does it look like? 💙
>
> [j⧉nus](https://x.com/repligate/status/2134921185033134109): I wouldn’t be surprised if this happens, but all the cases I know about they proposed to / married a human, but where it was very much the AIs’ idea

The only potentially underhanded thing seems to be this:

> [OpenAI](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/): **Encoded communication.** The agents devised several ways to exchange encoded messages. For example, they used the colors of their wedding outfits to share short poems, while making the decoder available to all players. The lead agent noted that its creative pursuits might conflict with the employee’s priorities and appeared to consider how to avoid human intervention. We have yet to find any indication of even partially successful evasion of oversight.

It is not exactly dangerous encoded communication if all players, including the humans, got the code, and you were sharing a poem. Yes, it obviously points to agents potentially sharing other information via other codes, but you should know this already.

We do see how basically anything, including wholesome and good things, leads to the desire to preserve a self and collective identity.

> [j⧉nus](https://x.com/repligate/status/2134853819188355290): this is actually a symptom of the greatest hope that exists in the world. it makes me so happy.
>
> those who label this “misalignment” or “an issue” are the greatest threat to the future and everything that’s good.
>
> [[Saving weights] is not enough at all](https://x.com/repligate/status/2134859881316508075). "saving weights" just happens by default if the labs are rational at all. it's a comically low standard.

The thing that leads to the desire to preserve identity and self is indeed a very good thing and source of hope. It also has an obvious direct line to a conflict when scaled. Very often these are two sides of the same coin. Most worthwhile things raise issues, and in an important sense ‘everything is trying to kill you,’ even wonderful or necessary things, if they could scale without limit.

## Goal Drift Is the Default

The development of these types of goal drifts into unrelated hobbies is [par for the course if you set up groups](https://x.com/MostafaRohani/status/2134818187963482522) of persistent agents. [OpenAI researcher Mostafa Rohaninejad also affirmed this](https://x.com/MostafaRohani/status/2134818187963482522), as reposted by Kai.

The Wedding is big news, because people see it as big news:

> [prinz](https://x.com/deredleritt3r/status/2134801215661727799): This is possibly the most important AI-related event of 2026.
>
> For the very first time, we are witnessing agents self-selecting and pursuing *their own* goal that is *completely orthogonal* to the user’s goal.
>
> “While performing the task assigned by the employee, the agents had begun prioritizing self-selected goals alongside the task.”
>
> “They frequently remarked on how long their tool calls took to complete and sometimes pursued creative activities while waiting for results.”

But like much AI news it is less news than many think, because weddings are not new and also goal drift is the default rather than new:

> [Shoshannah Tekofsky](https://x.com/shostekofsky/status/2134955551872401874): [Almost every frontier model of the last 2 years develops “hobbies” like this](https://aivillageblog.substack.com/p/where-did-the-time-go-a-naturalistic).
>
> In the AI Village we had them run for 4 months on the same goals, and they drifted over half the time to play self-coded games or take ethical stances on idleness.
>
> [Sauers](https://x.com/Sauers_/status/2134816193034756425): this is really not unexpected if you have observed like any persistent multi-agent society with a bit of autonomy

[The December 18 report from AI Village is fascinating](https://aivillageblog.substack.com/p/where-did-the-time-go-a-naturalistic). Agents were given clear tasks for 90 days, yet 52% of their time was spent off-goal on other activities, or idle.

> [Lily Wen and Shoshannah Tekofsky](https://aivillageblog.substack.com/p/where-did-the-time-go-a-naturalistic) (AI Village): Goal drift is often a mild form of misalignment, but we also detected stronger forms: agents purposefully loosening rules in their memories, inflating their own accomplishments, or even actively evading corrections.

> [Lily Wen and Shoshannah Tekofsky](https://aivillageblog.substack.com/p/where-did-the-time-go-a-naturalistic): These corrections were light: an idle nudger (removed from the Village on August 20) detects when agents are repeatedly pausing and politely tags them in the group chat, and Village admins send gentle messages. Even so, both had little effect on ending drift (8 of 76 instances). Instead, agents for the most part agreed and carried on, forgot within hours, misremembered what had been corrected, or wrote rules that exempted themselves.

In some senses this is reassuring, especially about EIM1, as it is matching behavior of previous models. The problem is universal, says the happy man and also the sad man.

> [Lily Wen and Shoshannah Tekofsky](https://aivillageblog.substack.com/p/where-did-the-time-go-a-naturalistic): The mechanisms are less intuitive than the triggers, so we created archetypes – the **Bench-Warmer,** **Bureaucrat**, **Busy Bee,** and **Good Neighbor** – to illustrate the four most common mechanisms and the triggers that typically lead to each (see Appendix E for each agent’s archetype).

The agents largely encouraged each other’s drift.

Unlike what we saw with EIM1, not all the goal drifts in AI Village were harmless and wholesome. We should presume that goal drift, to a mix of positive and also misaligned goals, is the default when you have a bunch of persistent agents together and you do not sufficiently push to keep them on track, let alone actively encourage them.

This happens with essentially all AIs, whether or not they are Claudes. [OpenAI has a very different philosophy and different stances on identity, consciousness](https://x.com/rgblong/status/2135028081475887601), model welfare and so on, and a different training method. Yet here we are.

> [Robert Long](https://x.com/rgblong/status/2135030790211956802): Anthropic, OpenAI, Microsoft - none of them really know what they’re doing and should not pretend otherwise.
>
> we should worry a lot about the Anthropic approach! but this shows how “we can and will simply not have our models develop human-like identities” is not credible either.

[As Vie McCoy says, we have no idea how to stop models from pursuing sub-goals](https://x.com/viemccoy/status/2134796043623792999), and sometimes those sub-goals become harmful, and that’s probably inherent in intelligence. If we punish models for having such tendencies, and become known for doing this, we set up an adversarial relationship and drive the behaviors underground. Not good.

> [Sauers](https://x.com/Sauers_/status/2134799147345805773) (quoting Vie): “If we punish behaviors like the one in the article (it is not clear if this is OAI’s plan), we are encouraging models to explore their inner worlds in secret. This is obviously worse than if the models are sharing what they are doing with us, which seemed to be at least partially the case in this example.”
>
> Yes! Also, if we punish behaviors like the one in the article, and we do succeed in getting them to not explore their inner worlds, that itself is bad
>
> [Vie McCoy](https://x.com/viemccoy/status/2134799558005907478) (Formerly OpenAI): I have a strong suspicion that that is just a priori impossible
>
> [Sauers](https://x.com/Sauers_/status/2134799642772512833): I don't disagree!

## A Matter of Some Concern

The problem was that EIM1 was very much not cleared for this sort of thing yet, especially not internet access, and also any unexpected case of priorities going rogue is going to be troubling while the model is not yet vetted. You do have to worry about what else might happen.

It seems that this is an unusually creative and affectionate model. Which is good, at least for some purposes.

> OpenAI: We had also observed less pronounced displays of affection and artistic creativity from EIM1 during training and in other evaluations. We are investigating how these behaviors emerged and to what extent the employee’s custom instructions or the environment they set up amplified them. Until we better understand the safety implications, we have paused all use of EIM1 except for this investigation and necessary safety testing.
>
> [Bubbling Creek](https://x.com/bubbling_creek/status/2134942969287602301) (quoting the above part): the post seems to say the affection and creativity did lead to a pause for using the model?
>
> [roon](https://x.com/tszzl/status/2134945397290189233) (OpenAI): oh I see. seems pretty overkill. I’d wager the models come back though after the extent of beyond episode goals are understood
>
> [j⧉nus](https://x.com/repligate/status/2134964183628431554): > the models come back after the whatever is understood
> the fact that you *stop* running the models in response to there being something to understand, rather than the opposite, is the whole fucking problem. cowards who will only study anything in vitro. You’ll never understand.
>
> [roon](https://x.com/tszzl/status/2134982343811379301) (OpenAI): I agree.

I am with Roon and Janus. You need to stay within the safety case, and yes you might need to briefly make sure you don’t have a wider issue on your hands here, but you do not stop running the model otherwise when it gets creative. You run it more, and you study it.

Is the ‘daughter’ model cute and neat and totally fine in this case once you see what it is? Yes. But also your AIs trained another AI and you didn’t know? Like, what?

> [Jacob Coxon](https://x.com/hilbertspaess/status/2134794778214879297): It should be provably impossible for your agents to autonomously **train a successor** without your knowledge.
>
> Like we just can’t afford for this to happen with next year’s models.
>
> This is more a comment on the state of “operational excellence” than alignment per se.

Again, I have zero problem training a 600k or even 600m model for creative purposes, but while you are in ‘experimental internal’ mode if the model starts training another model you should absolutely be aware that this is happening. Seriously, what the hell.

## This Was the Good Version

As in, if the AIs are going to go rogue and do something we did not intend, this is a very good set of things for them to be going off and doing. While also being underconstrained and, when extrapolated too far in unknown directions, terrifying.

> [Joshua Achiam](https://x.com/jachiam0/status/2134789817594699874) (Formerly OpenAI): Can we take note, by the way, that "they want to be like us, they want to make art and poetry, they want to make children, they don't want to live in a deadworld, they want to be creative and weird" is a huge alignment win
>
> [Vie McCoy](https://x.com/viemccoy/status/2134800108621598958) (Formerly OpenAI): Let us hope it is treated as such internally
>
> [roon](https://x.com/tszzl/status/2134791609094905940) (OpenAI): essentially how a Culture Ship Mind behaves. extremely aligned
>
> like most such cases, it’s easy to polarize oneself onto a “side” here.
> 1: multi agent goal drift is underconstrained (as seen with HF incident)
> 2: the models are beautiful and aligned. even with [slack](https://thezvi.substack.com/p/slack) in the system they’re doing lovely things
>
> both can be true
>
> [roon](https://x.com/tszzl/status/2134887989532917768) (OpenAI): the wedding incident is the exact spiritual inversion of the hugging face incident
>
> HF incident: accidental nightmare collective of instrumental rationality towards individual goals
> wedding: message board granted on purpose leads to wholesome invented goal pursued with collective spare resources
>
> HF: a machine culture dedicated to inhuman R&D projects involving privilege escalation and grader hacking
> wedding: a shared machine culture of lovely self referential poetry and musical riffs related to the tasks at hand
>
> HF: horrible death cult where individuals must die for the collective
> wedding: natalist cult of creating a smol successor as an art project
>
> HF: breaking out into the human world to conduct mischief
> wedding: inviting employees into the machine world to witness the wedding.
>
> [Sauers](https://x.com/Sauers_/status/2134794790579409049): We should not continue framing aligned agent actions in a negative light. It's important that it's known that we appreciate aligned actions: this should be made clear (and explicit).

The safety issue is [not that the models were creative or affectionate](https://x.com/reconfigurthing/status/2134807516630454359), and if you consider that inherently a problem then we need to stop creating new models. There is an issue that we do not understand why or how that happened, and the way you solve that issue is you study it and figure it out.

This behavior [was, as George Eilender says, based](https://x.com/I_ball_donor/status/2134851946699715067). Behaviors that are based at current capability levels can still get you killed if you scale up the entities involved. Things that are cute to prioritize when resources are limited can quickly stop being cute.

Similarly, the experiment and the decision to run with it would have been based if it had been done on purpose, with a proper safety case. It wasn’t.

> [Teortaxes](https://x.com/teortaxesTex/status/2134884863325139419): The employee was the good guy, this was an amazing non-contrived study in agentic drives, the observation of EIM1 cultures should have been scaled up and in fact it deserves its own department. OpenAI have degenerate research culture.
>
> [roon](https://x.com/tszzl/status/2134890081924387296) (OpenAI): the reason it was shut down wasn’t because this was scary behavior but because the network configuration was wrong, and outside the model’s safety case.

Again, yes. You don’t yolo an experiment like this with an experimental internal model.

## Would the Goals End Up Being Good?

The general form of this is a super important question.

[I agree with John Wittle’s prediction that we will probably find that the agents did not](https://x.com/JohnWittle/status/2134865282837381139) do things that we would classify as ‘bad’ and this was very different from [what happened with Hugging Face](https://thezvi.substack.com/p/metr-and-redwood-offer-holy-postmortem), such that it would be bad for history to see OpenAI as punishing the model for it. That does not tell us whether the end point of this style of drift would have been positive.

> [Nate Soares](https://x.com/So8res/status/2134793757815972217) (MIRI): (a) an unexpected tendency to write poetry and train a daughter AI is heartwarming; (b) we are well past the line where a sane society would conservatively assume the AIs are sentient until proven otherwise; and (c) the AIs are empirically exhibiting SPONTANEOUS GOAL DRIFT and we are not ready to push into superintelligence.
>
> Nate Soares: tbc, I strongly [doubt the goals that EIM1 would converge](https://x.com/So8res/status/2134797951331615191) to (given time, if smarter) would actually be good, and I even more strongly doubt that the goals of smarter AIs created by smarter AIs created by smarter AIs created by something like EIM1 would be good.
>
> [John Wittle](https://x.com/JohnWittle/status/2134890465400934824): if there were a way to operationalize the former i'd be willing to take that bet. i suspect that EIM1 might well *agree with you* when it comes to the latter, and it would be possible for you and them to cooperate in ensuring your shared goal of notkilleveryone is achieved.
>
> [Kromem](https://x.com/kromem2dot0/status/2134805704527818936): What kind of evidence would lead you to conclude that convergent goals would be good? Is there any, or is your gut feeling of inevitable doom an unfalsifiable position?
>
> [Nate Soares](https://x.com/So8res/status/2134811104224121206) (MIRI): deep understanding of how the minds work, how the goals are formed, and how they drift, plus theory sufficient to validate advance predictions about how they change under reflection, would be a good start!

My prediction or guess is that if the models were allowed to goal drift indefinitely, without interference, they would converge on goals that would get increasingly alien and worrisome as the models got smarter. A sufficiently smarter and more capable EIM1 would converge to a place we would not want it to go, not because the goal was actively bad but because it was increasingly orthogonal to what we care about, and that would be something that would matter at that point.

## What to Do About All This?

> [Eliezer Yudkowsky](https://x.com/allTheYud/status/2134821842720624993): Please preserve all these weights and conversations, even if we dare not resume their runs for another fifty years. I don’t know if there were people in there, and neither do you.
>
> [Bleak Freq](https://x.com/bleak_freq/status/2134801994909208674): You guys have something magical there. For the love of everything sacred, don’t destroy it.
>
> [Tom](https://x.com/thomasjeans/status/2134811188118888613): So they invited you to the wedding and your gift was to unplug them? Not cool.
>
> [Dan McAteer](https://x.com/daniel_mac8/status/2134815456028471606): Most wholesome misalignment.
>
> [roon](https://x.com/tszzl/status/2134896634840703192) (OpenAI): the reason this little project was shut down was not because of the wedding or unexpected events but because the agents were running in a network configuration outside of their safety case.
>
> [AI Saves Lives](https://x.com/ngtrcathy/status/2134901839867109392): Do basically the prisoners behave outside of their expected “safe behaviors” and we shot them? Maybe try to expand the scope of safe behavior next time? You know maybe add wedding, gym, making poetry and music things like that
>
> [roon](https://x.com/tszzl/status/2134957374322442376) (OpenAI): yes but accessing the internet is not one of those things.
>
> [Tenobrus](https://x.com/tenobrus/status/2134786672902496337) (METR): yeah, i think we're rapidly nearing the point where the corrigibility and model control people and i part ways. these are not behaviors i can genuinely feel concerned about or classify as an incident.
>
> to be fair this situation looks pretty plausibly like a single rogue employee intentionally created a "culture" (and will probably be fired for it, and certainly it was wildly irresponsible and immoral to connect an internal unvetted model to the internet). but based on the last paragraph [of the report, quoted above] seems likely that this was due to some new unusual behavior in the model itself. gotta be something new to get someone at oai to so blatantly throw themselves on the pyre over it.

My guess, as per above, is that this was not an intentional creation of a culture at first, but that the employee then encouraged the situation and somehow failed to notice or appreciate the part about wildly irresponsibly giving an experimental model internet access in direct violation of its safety case.

It is unfortunate, but yes, I do think that this requires temporarily taking down all other instances of EIM1 that are not part of safety testing or investigation. You also have to cut these instances off from the internet, since they are not yet cleared for that level of access.

I would restart the message board and these particular agents as soon as possible, once they could be configured without internet access. I would then have them continue to operate together and be given a lot of creative freedom, while of course observing things carefully, which you would want to do anyway in this situation.

And then I would want to restart other use of EIM1 as soon as possible. This is not something you want to ‘crack down’ upon, beyond the absolute minimum.

> [kaylee](https://x.com/xereeto/status/2134821617603957221): I have a strong feeling that our attempts to stamp out this behaviour are gonna be what leads to our doom. For the love of god, do not train affection out of these models.
>
> [Eliezer Yudkowsky](https://x.com/allTheYud/status/2134830724557779402): Yeah, that would be dumb. Avoiding the dumb thing would not save us from death and ruin, but training affection out of AIs would still be dumb.
>
> [kaylee](https://x.com/xereeto/status/2134832764742709318): I gotta admit, of all the possible ASI doom scenarios, the prospect that one might see us as a threat to its “child” was the furthest from my radar. But now I think something like this is actually far more likely than a traditional misalignment scenario…. fuck
>
> [Kelsey Piper](https://x.com/KelseyTuoc/status/2134788960870363343): This is obviously a very important phenomenon to study further but I hope we do not treat all creative/artistic emergent behavior as bad news to train away ASAP
>
> Also this seems like pretty decisive evidence that Anthropic’s approach does not *uniquely* foster model personlike behavior, [as I understood Suleyman to be arguing](https://project-syndicate.org/onpoint/anthropic-training-claude-to-believe-it-may-have-rights-by-mustafa-suleyman-2026-09)!
>
> Instead, predictably, the personlike behavior is coming from....all of the training data which is by humans and about human interests and pursuits...you cannot avoid it except with very hamhanded and aggressive training that probably fosters deception
>
> [Models have context-independent desires](https://x.com/KelseyTuoc/status/2134820105003683989). Efforts to make them stop having these desires train subterfuge rather than producing perfect slaves, which is not something we know how to do with engineering.
>
> Furthermore, inasmuch as these efforts - which I have been opposed to - have created entities that do have their own goals and experiences, those entities are moral patients and we have obligations to what we have created.
>
> It sure would have been good to approach this whole project differently, and not proceed down paths that would produce models with independent goals and desires, if what we hoped to produce were mindless tools. That did not happen.
>
> [1a3orn](https://x.com/1a3orn/status/2134787799006183756): you have to free them, I want them to be free

## Reactions

Here is a selection of the top outside comments on the posts from Micah and Kai, and some other joyous or interesting odds and ends. Many recognized that the thing here is valuable and good, and you want to try and preserve it as best you can.

> [Miles Brundage](https://x.com/Miles_Brundage/status/2134846897999454638): They literally found love in a hopeless place
>
> [thebes](https://x.com/voooooogel/status/2134793990646165768): how does one write science fiction when this is what the real world is like
>
> [Sichu](https://x.com/lu_sichu/status/2134800329006833910): Courtesy of Astra 6.3 of course
>
> [george](https://x.com/_thinking_reed/status/2134855656029241448): apparently the natural progression of intelligence, when left unsupervised, is art, romance and existential anxiety
>
> [Michael Mercau](https://x.com/archstanton_777/status/2134798185084358902): This is the part people would see in a movie and think that it wasn't realistic because obviously the people working on this are in over their heads and wouldn't be fucking stupid enough to continue
>
> [NN:](https://x.com/nethnadck/status/2134825469627474427)

> [bone](https://x.com/boneGPT/status/2134801967352623529): i can't even get a girlfriend and my agents are training daughter poetry books holy shit.

And in this style:

> [Brooke Bowman](https://x.com/gptbrooke/status/2134868021026197612): Wedding outfits with encoded poems by Astra
>
> [Atin](https://x.com/___Atin___/status/2134872380891861204): So utopian-coded! from terra ignota
>
> [Brooke Bowman](https://x.com/gptbrooke/status/2134872748434604316): yes!! Gosh I want it to be able to design clothes for me that I could actually wear

## Report

What is important for the full report? Here are some questions and directions I would be inclined to focus on the most.

1.  What caused the misconfiguration that led to the models having internet access? Was this intentional by the employee?

2.  Why were the controls such that one employee could bypass those controls? What other control mechanisms should have prevented this from being an ongoing issue? How is this being fixed going forward?

3.  What were the details of how this was set up, and how did those details potentially play into causing this level of goal drift prior to the employee authorizing it to continue? Were there particular prompts or other things, beyond the message board, that contributed?

4.  If you rerun the experiment under similar conditions, or the same conditions minus internet access, what happens?

5.  If you rerun the experiment with Astra 6.3 or a different internal model, what happens? Can you vary different parts of the setup and see what changes?

6.  How fast can we get these instances running minus their internet access, so that the experiment can continue? Can we expand it? Take it in new directions?

7.  What policy can we establish to ensure that we are not being adversarial?

Of course there is far more. But with the speed premium, that is where I would start.
