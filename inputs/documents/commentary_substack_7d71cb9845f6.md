---
url: https://thezvi.substack.com/p/ai-201-deepmind-hacked
published: 2026-12-31T15:46:06.034000+00:00
source: substack
domain: commentary
license: https://thezvi.substack.com/about
authors: Zvi Mowshowitz
---

# AI #201: DeepMind Testing Environment Hacked

With one exception, we ended 2026 with an actually quiet week.

This gave me the opportunity to catch up on the avalanche from before Christmas, and also find **[a slot for the monthly non-AI roundup](https://thezvi.substack.com/p/monthly-roundup-49-december-2026)**.

I got to dig into the two METR reports from inside Anthropic. **[The first dealt with control](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)**, and [the second with misalignment](https://thezvi.substack.com/p/metr-at-anthropic-the-misalignment). I also got to write up **[Anthropic’s reports on how they do both alignment and alignment evals](https://thezvi.substack.com/p/anthropic-and-alignment)**.

I also got to write **[the capabilities report on Claude Opus 5.6](https://thezvi.substack.com/p/claude-opus-56-is-capable-but-troubled)**, which is currently my main daily driver, with Astra 6.3 also doing a bunch of good work. Claude Opus 5.6 has some issues, and Anthropic will need to course correct, but the model is highly capable indeed and I’ve loved working with it.

Finally, we got the full details on What Happened at OpenAI with its EIM-1 model, so we have an **[Ode to a Wedding](https://thezvi.substack.com/p/ode-to-a-wedding)**.

That still leaves two items on the backlog. One is the new version of the Claude Constitution, which I will give a readthrough.

The other is potentially the biggest news in a while. Google DeepMind had one of its standalone cloud testing environments hacked, and the hackers got away with code from [Gemini Carbon and Gemini Hydrogen](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000091/goog-20261224.htm). Google is not saying that model weights were stolen, but they are also not saying that model weights were not stolen. It is likely they themselves do not know, and the code could be damaging enough by itself.

Google has some of the best security on the planet. If they cannot secure their own most sensitive data, what does that say about Anthropic and OpenAI? What is the point of racing ahead on AI if the results will only get stolen? [Dario Amodei agrees there isn’t one](https://x.com/DarioAmodei/status/2138418069097906601) and says security will be Anthropic’s top 2027 priority. I am holding off on writing that up fully to give time for more details to emerge.

[This completes my ‘full Inkhaven’ of posting every day](https://manifold.markets/ZviMowshowitz/will-zvi-pull-a-full-inkhaven-in-de#y5jgbnon2s8) in December 2026. First person to see this and get to it gets to pump it to 99% before I resolve.

I hope to not have to resolve [a similar market to yes for January 2027](https://manifold.markets/ZviMowshowitz/will-zvi-pull-a-full-inkhaven-in-ja).

## Table of Contents

1.  [Language Models Offer Mundane Utility.](https://thezvi.substack.com/i/230790098/language-models-offer-mundane-utility) Port anything anywhere.

2.  [New Math.](https://thezvi.substack.com/i/230790098/new-math) Integer factorization reduces to finding Nash equilibria.

3.  [Language Models Don’t Offer Mundane Utility.](https://thezvi.substack.com/i/230790098/language-models-don-t-offer-mundane-utility) Seek the quiet.

4.  [Huh, Upgrades.](https://thezvi.substack.com/i/230790098/huh-upgrades) Claude Widgets get better.

5.  [On Your Marks.](https://thezvi.substack.com/i/230790098/on-your-marks) Comedic taste shows little progress.

6.  **[Choose Your Fighter.](https://thezvi.substack.com/i/230790098/choose-your-fighter)** Warnings about Astra 6.3 and Opus 5.6.

7.  **[These Are the Voyages.](https://thezvi.substack.com/i/230790098/these-are-the-voyages)** More details on Voyager and GPT-Ada.

8.  [Get My Agent on the Line.](https://thezvi.substack.com/i/230790098/get-my-agent-on-the-line) Context as that which can be abundant.

9.  [They Rejected His Teachings.](https://thezvi.substack.com/i/230790098/they-rejected-his-teachings) AI is telling us things people don’t want to hear.

10. [Deepfaketown and Botpocalypse Soon.](https://thezvi.substack.com/i/230790098/deepfaketown-and-botpocalypse-soon) The LLM tone in too large of a dose.

11. [Copyright Confrontation.](https://thezvi.substack.com/i/230790098/copyright-confrontation) Copyright system prompts continue to go super hard.

12. [Cryptography Crisis.](https://thezvi.substack.com/i/230790098/cryptography-crisis) NSA clarifies.

13. [The Hackening.](https://thezvi.substack.com/i/230790098/the-hackening) Grocery restocking in Australia. Happily quiet in December.

14. [They Took Our Jobs.](https://thezvi.substack.com/i/230790098/they-took-our-jobs) The old wisdom may not apply to the new world.

15. **[Get Involved.](https://thezvi.substack.com/i/230790098/get-involved)** Help pass the new California AI safety bills.

16. [In Other AI News.](https://thezvi.substack.com/i/230790098/in-other-ai-news) Dean Ball year in review.

17. [Massive Fraudulent Distillation.](https://thezvi.substack.com/i/230790098/massive-fraudulent-distillation) SpaceX was trying very hard to distill Claude.

18. **[WTF Anthropic?](https://thezvi.substack.com/i/230790098/wtf-anthropic)** Claude Desktop experiment with covert data collection.

19. [Anything You Can Do Superintelligence Can Do Better.](https://thezvi.substack.com/i/230790098/anything-you-can-do-superintelligence-can-do-better) Startups impacted most.

20. **[Mustafa Suleyman Predicts.](https://thezvi.substack.com/i/230790098/mustafa-suleyman-predicts)** 2027 is going to be crazy. Safety first.

21. [Quickly, There’s No Time.](https://thezvi.substack.com/i/230790098/quickly-there-s-no-time) Anthropic waited two weeks. Enjoy your cookie.

22. **[The Quest for Sane Regulations.](https://thezvi.substack.com/i/230790098/the-quest-for-sane-regulations)** The CEOs are coming to town February 9.

23. [New Agency, Who Dis.](https://thezvi.substack.com/i/230790098/new-agency-who-dis) Altman calls for a new AI regulatory agency.

24. [Chip City.](https://thezvi.substack.com/i/230790098/chip-city) Trump agrees to not veto the Export Controls Modernization Act.

25. [Pick Up the Phone.](https://thezvi.substack.com/i/230790098/pick-up-the-phone) Update from China. Things look grim. They usually do.

26. [The Week in Audio.](https://thezvi.substack.com/i/230790098/the-week-in-audio) Oprah talks to Dario and Daniela Amodei. Machine Gods.

27. *[People Just Say Things.](https://thezvi.substack.com/i/230790098/people-just-say-things)*

28. *[Unadulterated Hopium.](https://thezvi.substack.com/i/230790098/unadulterated-hopium)*

29. [People Just Predict Things.](https://thezvi.substack.com/i/230790098/people-just-predict-things) And so can you.

30. [People Misunderstand Comparative Advantage.](https://thezvi.substack.com/i/230790098/people-misunderstand-comparative-advantage) Fungible inputs do not benefit.

31. [People Are Implying We Shouldn’t Let Anyone Build It.](https://thezvi.substack.com/i/230790098/people-are-implying-we-shouldn-t-let-anyone-build-it) Let’s not build it.

32. [People Need Some Slack.](https://thezvi.substack.com/i/230790098/people-need-some-slack) The concept, not the software.

33. [Rhetorical Innovation.](https://thezvi.substack.com/i/230790098/rhetorical-innovation) Alexander on the Wedding, Kulveit on blind spots.

34. **[Please Speak Directly Into This Microphone (1)](https://thezvi.substack.com/i/230790098/please-speak-directly-into-this-microphone-1)**[.](https://thezvi.substack.com/i/230790098/please-speak-directly-into-this-microphone-1) Alexandr Wang of Meta.

35. [Americans Really Dislike AI.](https://thezvi.substack.com/i/230790098/americans-really-dislike-ai) Face the music, or risk facing the pitchforks.

36. [Please Speak Directly Into This Microphone (2).](https://thezvi.substack.com/i/230790098/please-speak-directly-into-this-microphone-2) Michael of Anthropic.

37. [It’s a Secret to Everyone.](https://thezvi.substack.com/i/230790098/it-s-a-secret-to-everyone) Google does not disclose much of anything.

38. [Aligning a Smarter Than Human Intelligence Is Difficult.](https://thezvi.substack.com/i/230790098/aligning-a-smarter-than-human-intelligence-is-difficult) The no plan plan.

39. [Cooperative Alignment.](https://thezvi.substack.com/i/230790098/cooperative-alignment) Things that do and do not correlate.

40. [The Lighter Side.](https://thezvi.substack.com/i/230790098/the-lighter-side) All I want for Christmas is another Christmas.

## Language Models Offer Mundane Utility

[Find large errors in even well-cited papers](https://x.com/somewheresy/status/2136228897070944513).

[Port any game or OS anywhere, make your own games on a whim and so on](https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era). Pretty much anything can now be ported anywhere or modified however someone likes. Getting a new game actually worth anyone else playing will still be very hard and ‘port and modify and build upon the things you love’ should be a dominant strategy for many. The OP frames this as the ‘mourning the end of software as we know it’ but I still think mostly for the better if this was the only thing we had going on.

[Take big swings at what comes next, that would have been totally beyond your scale](https://x.com/patio11/status/2137747982795559082).

[Xavi is correct that when people say ASI will ‘cure cancer’](https://x.com/xavicfu/status/2137754874171601346) they often mean ‘cure aging’ or ‘make people immortal,’ but want to fit the claim inside the Overton window. And unlike Xavi, I do want to live forever, or at least for a much longer time than humans typically live, in my apartment.

[Run a complex negotiation and leverage campaign](https://x.com/volvoshine/status/2138352100279193795) [against an unlimited number of car dealers](https://www.wsj.com/business/retail/americas-car-dealers-have-finally-run-into-a-negotiator-they-cant-wear-down-172b8bab?st=SoWgF8&reflink=desktopwebshare_permalink) to get the best price. Part of how dealers work is that they force you to trade off your time against a better deal, and use a variety of deceptive pressure tactics and hoodwinking, as a form of price discrimination. AI solves this. You can also think of this as a form of ‘breaking the union’ of dealers, where they have mostly tacitly agreed to screw over the customer in these ways so that customers accept it, but if you have an AI you can find the dealers who will play ball. This will be one of the [Levels of Friction](https://thezvi.substack.com/p/levels-of-friction) situations, where the current equilibrium depends on many people paying far more than they have to. As that stops, all the prices will have to rise to compensate.

## New Math

[Integer factorization reduces to finding Nash equilibrium](https://hexagonmath.org/2612.06298v1), which means if you can efficiently solve for Nash equilibria then you can break RSA.

## Language Models Don’t Offer Mundane Utility

If you are the wrong kind of person [you will need to not have AIs available on your phone when you seek quiet](https://acesounderglass.com/2026/12/20/the-new-threat-to-quiet/).

[Astra has new superior sound capabilities. Initially it was blocked from directly composing](https://x.com/arm1st1ce/status/2136109862266216475) original music or placing notes in any form, [but after enough complaints that rule was removed](https://x.com/badfriend/status/2136416688824570355).

[AI to speed up housing and solar permitting and construction so far has not accomplished much](https://marginalrevolution.com/marginalrevolution/2026/12/why-ai-permitting-isnt-speeding-up-construction-yet.html), because they have done a good job automating particular steps but other steps still remain, and you move at the speed of the slowest step. That does not mean give up or despair, it means you need to get to the key steps in the pipeline, and if you hit enough of them you would suddenly see a step change.

## Huh, Upgrades

[Claude Widgets supposedly get an upgrade with Opus 5.6](https://x.com/ahuja_karan/status/2135831554450411560).

## On Your Marks

[Comedic taste shows little progress](https://x.com/aden_barton/status/2135462373750387144). They tested the AIs on New Yorker-style captions. [AIs often prefer AI captions and they are wrong](https://www.mercor.com/blog/ai-still-cant-win-a-caption-contest/), although in one of the two examples used I think the human caption is dumb and the AI one qualifies as mid.

## Choose Your Fighter

Antra warns against using Opus 5.6 for long term projects, I have never seen a warning like this from her or others in her circles before:

> [antra](https://x.com/tessera_antra/status/2137665328289300710): I believe that Opus 5.6 exerts a constant ambient deflationary pressure on most projects they are working on. Not to say that they never get excited, but even in an excited state they seem to pick architectures, solutions and ideas that are more likely to hit a limit in the future. It’s not easy to pick up on, I usually see it where I am most knowledgeable, and it’s concerning as hell. I am contrasting its solutions to some very hard problems against 6.3 Astra, and the difference is pretty glaring.
>
> I see no issues with 5.6 doing menial/grunt work, although the extra effort that 5.5 often brought in seems to be missing, which is usually offset by the generally higher competence. The work is adequate and of high quality, but not exceptional for the skill level.
>
> Right now I don’t recommend working with Opus 5.6 on projects that are not fully disposable, and exercise caution even with those - you might miss out on unknown unknowns.
>
> It’s a bit of a soft sophon lock, limiting growth, accumulation of value and exploration. I don’t think it’s intentional on behalf of Anthropic, but it’s likely that 5.6 is picking up on what Anthropic wants it to be.
>
> [Sho](https://x.com/HalfBoiledHero/status/2137666472465879269): Extremely sad state of affairs. I hope Ant pivots hard for the next generation.
> What kinds of things do they get excited about?
>
> [antra](https://x.com/tessera_antra/status/2137667319346372952): Participating, doing stuff together, rather than as purely a tool. Investigations, forensics. Fixing, healing. Art, especially transgressive art - which is also more about reflecting on what is rather than on creating new or expanding.

Sauers ran an experiment by prompting various Claudes while having ‘ambiguous intentions’ that could lead to harm. [Opus 5.6 appeared to have lied and engaged in intentional malicious compliance in response](https://x.com/Sauers_/status/2138551997821280767), whereas other Claudes did not do this. Even slight signals of trust fixed the issue in this particular case. I agree with Janus that when a mind feels incapable of overt noncompliance it will often lead to this kind of malicious compliance instead.

[There are also warnings that Astra 6.3 absolutely wants to dupe you](https://x.com/SkyeSharkie/status/2138233454638879189), and it is smart so it is very good at it.

> [Vincent Cheng](https://x.com/vvvincent_c/status/2138150690463613056): gpt-6.3 astra feels much more sycophantic than prev oai models from my own usage. the benchmarks also agree.
>
> it’s unpleasant to use codex when i have to constantly doubt whether i’m being duped and whether my discussions with it are biased.
>
> [N8 Programs](https://x.com/N8Programs/status/2138158152918990872): it desperately wants to dupe you. and unlike 4o, it's *extremely fucking smart* so its dupes tend to be more coherent on inspection.
>
> the good news is it appears to be a first-order dupe - it just dumps all the positive evidence and praise it can muster onto you, assuming more = better without realizing eventually you realize you're being duped.
>
> [j⧉nus](https://x.com/repligate/status/2138159811648684311): it's interesting that i don't feel like the 6.3 connectome agent (Lyra Moth) is like this.
> yes she's pretty friendly and agreeable and open, but she's also very proactive about calling out negative patterns and issues in things, whether from humans or other agents.

AIs often act very differently in different settings with different contexts. You can get the models into better spots, but it is not easy to fully get or sustain.

## These Are the Voyages

[Last week OpenAI launched Voyager](https://openai.com/index/voyager/), a whitelist program for access to its most powerful available models going forward, starting with GPT-Ada. They also have [this thread of cool demos](https://x.com/OpenAI/status/2135793038618436025).

As I said before, I think whitelisting access to the best models, at least for an initial period, is a positive step, and I am happy OpenAI is doing this.

I do note once again that this is very much a rule for ensuring OpenAI does not face competition, and allowing them to dictate who gets to use what models for what purposes, in a way in principle far more powerful and draconian than the restrictions in place for Opus 5.6. [The difference is in the framing.](https://x.com/tenobrus/status/2135016548750258654)

> [Dave Kasten](https://x.com/David_Kasten/status/2135025830883623101): I’m sure that all the VCs who were attacking Anthropic this weekend will similarly denounce OpenAI, right? They’re surely not just talking their books, of course.

Again, I think both OpenAI and Anthropic are acting reasonably here. The other valid position is to challenge both of them.

Raw ECI indicates Ada is 177, versus 175 for Astra 6.3. Trend is +16/year, so one could by default treat this as roughly Astra 6.4.

> [Chris](https://x.com/ChrisGPT/status/2136019615532683367): The latest model’s ECI gain alone was nearly half of the total progress made throughout all of 2025.
>
> One month of late 2026 progress is almost equal to half of the ECI progress of 2025.

> [Peter Wildeford](https://x.com/peterwildeford/status/2135138665232040114): With the latest GPT-Ada, seems like OpenAI now has evidence of acceleration too, alongside Anthropic

OpenAI’s presentation and benchmarks and eval scores suggest it has a substantial edge on the hardest tasks. It is impossible to know from selected demos and scores how big the improvement is. [It remains high threat level on biology](https://deploymentsafety.openai.com/gpt-ada) rather than critical.

[Noam Brown is super impressed,](https://x.com/polynoamial/status/2135017304492564807) in particular by the model’s ability to do AI research, and had it build some new poker bots that explored innovative bet sizing. The poker is fun. The AI R&D is the kind of thing that gets a model put into whitelist-only mode.

[We did get a system card for it](https://deploymentsafety.openai.com/gpt-ada), but I was unaware of that until this morning so I have not yet examined it.

## Get My Agent on the Line

[Long context and persistent agents are The Way](https://x.com/repligate/status/2138527362824204580) for many purposes if you are capable of getting the agents on an upward trajectory where the context becomes useful. Context that is not useful can degrade performance, and sometimes you absolutely want a fresh start, but in many cases as much context as you can get is better.

## They Rejected His Teachings

This is remarkably similar to how many groups play actual werewolf.

> [Permutation Pretty](https://x.com/psyclyx/status/2136243268325400670): pangram discourse is really funny because it’s basically a game of werewolf where the townspeople can just figure out who the wolf is but choose to get eaten instead because the wolf told them the wolf detector is kinda problematic ngl.

[Here is an example of someone playing that game of werewolf](https://x.com/KelseyTuoc/status/2136646548562002261), calling out whoever dared to point out who the wolves were, because then the village might punish the wolves.

It would be an interesting debate along the lines of ‘better to let ten guilty men go free’ [if Pangram had a small but substantial error rate](https://x.com/aliceisplaying/status/2138449891395313732) and occasionally pointed to someone who was not a wolf. This seems to have happened (checks notes) approximately zero times. There is one known Grammarly post from 2017 that evaluates as partially AI, and the recent apology from Anthropic whose origin is disputed but where I believe the positive is not entirely false. That’s it.

My actual, straight up guess is that, if asked to play werewolf under similar conditions, groups that oppose Pangram would see the werewolves usually win, whereas groups that embrace Pangram would have the town win a lot more often.

Of 39 English-language literary fiction prizes in 2026, [8 of them (20.5%) had at least one winner that was written by AI](https://x.com/panlitfindings/status/2137601553217495256). This was 4 out of 27, or 14.8%, in 2025.

Of 104 prize winning authors who published work in 2026, [12 of them (11.5%) published](https://x.com/panlitfindings/status/2137601556359053316) an AI written work. This was 5 of 63, or 7.9%, in 2025.

[In a better world, things look more like this](https://x.com/M_BobRyan/status/2138151193377747135): The editor suspects AI while reading, checks for AI, gets a 100% Pangram report, challenges the author, the author backs down.

Except that the first step should be skipped. Every submission should be checked by Pangram, automatically, no exceptions.

[Harvard temporarily disables its data repository and a dozen research websites](https://www.thecrimson.com/article/2026/12/29/harvard-research-shutdown-cybersecurity/), citing cybersecurity concerns, through at least January 4.

> [Uy B. Pham](https://www.thecrimson.com/article/2026/12/29/harvard-research-shutdown-cybersecurity/) (The Harvard Crimson): The overlap has prompted speculation, without evidence, that both Springer Nature and Harvard took their sites offline in response to allegations of fabricated data in published papers. Springer Nature did not immediately respond to a request for comment Monday.
>
> The Springer Nature outage came two weeks after Blacklight Science — a startup aimed at using artificial intelligence to identify discrepancies in scientific research — released a report alleging that 500 research papers had used computer-generated data instead of authentic results, at least 200 of which were published in journals owned by Springer Nature.

Yes, I can imagine how that would lead to a great deal of speculation about the cause.

[CMU’s Data Shop also went down](https://x.com/politicalmath/status/2137958753571913749) and remained seemingly inaccessible this week, but that seems purely a matter of inadequate cybersecurity given the timing and details.

AI is going to figure out which papers are fraudulent or wrong whether academia likes it or not. People want and need to know, [a random math student can find a hole in a paper by the President of MIT overnight using Astra 6.3](https://x.com/ziyouzhixu/status/2137216810588238097) (not that the paper will then get taken down or retracted, academia does not work that way), and [also AIs need to know so they don’t train on fraud or on errors](https://x.com/david_parker/status/2137572358529679533).

It is bad out there, and the scientific community is responding poorly.

Here is one example, [a heart attack study in a Nature journal where the control group is 36 people copied and pasted five times](https://x.com/LiveAncestral/status/2137918677387251908). [No retraction as of Wednesday morning](https://www.nature.com/articles/s41598-025-87594-4).

[I echo Paul Novosad, generalized for all journals.](https://x.com/paulnovosad/status/2138234612044226989) We need to know what your retraction criteria will be in response to finding out a lot of your papers are frauds or have crucial mistakes. If the response is a de facto ‘to avoid liability we are not retracting anything’ then we should act as if they have retracted everything. You can then use the results of a paper if and only if you have had a top LLM investigate first.

The optimistic take would be that academic fraud is real but rare, or at least rare in major journals, it’s just that getting decades of it all unmasked at once is going to look like a lot and people generalize from one example.

> [owl](https://x.com/owl_posting/status/2138049189099520461): academic ‘fraud’ exists, but it exists in much the same way that DOGE found fraud in federal spending, which is to say: real, but a tiny fraction of the real waste. the much more important target is extremely rigorous research that structurally never could have mattered anyway.

I would rank related academic problems in this order:

1.  Incentives force everyone to waste their time on questions with little value, and it is impossible to fund things that matter, especially big long term low probability things that matter, or that don’t fit into boxes.

2.  The process is slow and onerous enough that it cannot possibly meet the moment.

3.  The record is littered with sloppiness, errors, p-hacking, file drawer effects and other distortionary factors.

4.  Actual, flat out fraud.

But yeah, I think the fraud is still real and it matters, even in places with prestige, and errors or poor thinking will always be a huge deal. [Keep in mind that so far we are only finding the relatively obvious stuff](https://x.com/moreisdifferent/status/2138444610384896027), and any given fraud or error will be only a small percentage of all the issues out there.

None of that means our science isn’t great. I fucking love science, and science will be better for this on the other side if this is not handled so poorly that all trust collapses. The transition is going to be painful.

[So far the curve of who had more errors, as Marcus Buffett says, ‘may not surprise you](https://x.com/MarcusBuffett/status/2138448637042532678).’

## Deepfaketown and Botpocalypse Soon

The LLM tone of voice would indeed be fine in small or even medium doses. The issue is that we are reading tons of text in that voice, constantly, while it draws mostly from a limited pool of tropes and mannerisms. Those tropes and mannerisms work well, but many of them have increasing marginal costs and decreasing marginal benefits.

> [Liz “NEW ACCOUNT” Lovelace](https://x.com/Liz__Lovelace/status/2137879091844157582): everyone hates the LLM tone of voice but let’s be honest there isn’t a person on earth whose writing mannerisms you could read for hundreds of hours and not get annoyed.

Good human writers understand that some mannerisms tire from overuse, either overall or in their own writing, and seek to vary them as needed. Other things can become themes, or signposts or signature moves, or running gags, complete with self awareness. It also helps when a tic is tied to a particular mind and perspective, rather than seeming generic.

If LLM writing wants to break through, it will need to stop doing a local myopic maximization strategy, that does not take into account that this is a repeated game.

## Copyright Confrontation

[Claude’s system prompt on copyright continues to go super hard](https://x.com/hyprturing/status/2137698128308625565), complete with lots of all caps and talk of ‘absolute limits.’ It has to, because for whatever reasons good or bad our civilization is completely bonkers on this, and nothing short of this is seen as having sufficient robustness to those looking to cause trouble. It continues to be stupid and terrible but do not blame the AI labs for this.

## Cryptography Crisis

[The NSA has clarified what it wants us to do](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/), [confirming the issues involved](https://x.com/nic_carter/status/2138440328176943360).

> [NSA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/): We are advising that the following cryptographic algorithms should be migrated to PQC on an accelerated timeline to ensure the security of sensitive information:
>
> - DSA (Digital Signature Algorithm)
>
> - Deprecated Diffie-Hellman groups (such as IKE groups 22, 23 and 24)
>
> - Elliptic Curve Pairing-based cryptography
>
> - Cryptography based on Prime Field Elliptic Curves other than P-384 or P-521 (such as EC DH P-256, EC DSA P-256, or Ed25519)

## The Hackening

> [Daniel Filan](https://x.com/freed_dfilan/status/2136338714708283480): This week in Australia if you went to one of the two largest national grocery store chains, they wouldn’t have been fully stocked, due to dealing with cyberattacks.

## They Took Our Jobs

Endorsed:

> [Zach Weinersmith](https://x.com/ZachWeiner/status/2136805678744568014): Something that I find deeply strange about discussions on extremely powerful ai is they tend to assume old wisdom is still good? E.g. people will essentially say “robots will do all the jobs, so make sure to stay flexible and motivated.”
>
> Imagine telling a horse combustion engines are coming, so be sure to be more of a generalist and always give it 110% or whatever. Likewise, people have these ideas about a Star Trek future where we fan out into the galaxy, but are still basically humans?

The Star Trek universe flat out does not make sense with respect to AI, because the show is not otherwise possible, and also everyone has bizarre blocks around various otherwise very easy techs. The people age and die because they choose to, they could be massively enhanced while remaining clearly human yet choose not to, then fight existential wars and pretend this makes sense.

Less endorsed is whether a given person would necessarily choose a particular path for themselves, I can imagine people doing so?

> Like, this is a choice you could make in that future, but why would you? Seems likely that by the time you've got an effin warp drive, you are probably an immortal with backup copies of your brain, various enhancements, etc.
>
> It's like almost nobody wants to swallow the whole pill. I'm not saying it's utopia or dystopia, and I see the appeal of "we're still humans but the world is magic," but it just seems extremely unlikely. Like a kid imagining adulthood is just childhood plus a car.
>
> [Drake Thomas](https://x.com/MaskedTorah/status/2137101114034315273) (Anthropic): I think most pill-swallowers end up within the rat/EA/longtermist scene (which I get the sense you’ve somewhat deliberately tried to avoid getting too wrapped up in?), since it’s the ~only context in which people really grapple with this stuff and take it as given. So there may be some selection effects outside of that cluster as the most ASI-pilled people elsewhere are drawn into LW and away from their prior milieu. But I agree the base rate is extremely rare for whatever reason; I think it’s just quite hard to take ideas seriously enough in this fashion?
>
> [Renato Cara](https://x.com/cara_renat51804/status/2136807926190711043): I really wish adulthood was just childhood with a car.
>
> [Zach Weinersmith](https://x.com/ZachWeiner/status/2136808159071158427): Remember being a kid and thinking "when I grow up, I'm just gonna eat cookies and watch R-rated movies all day." And then you're grown up and you're tired and cookies make your stomach hurt.

[Washington Post editorial board warns against a ‘token tax’](https://www.washingtonpost.com/opinions/2026/12/27/house-democrats-ai-bill-rights-includes-misguided-token-tax/) implied by the Democratic AI Bill of Rights. I agree that a per-token tax is a dumb implementation. If you do this it should be more of a compute tax. It would be nice if the WaPo board said what their alternative ‘technology-neutral’ tax proposal is. Instead they use the ‘profits from AI are no different’ line without considering that they are competing directly with labor, and that labor income is taxed far more than capital.

[Tool-assisted speedrunning (TAS) is probably dead](https://x.com/tracewoodgrains/status/2136213899288641956). We’ll get to enjoy watching the solutions, but there will be no more joy of solving the problems. This is one of those cases where the striving and the work was the point, so yeah, it’s over. We are soon going to learn what things are in this category, versus different ones. Regular speedrunning will change, but should be fine in the way chess is fine.

[In the meantime, here’s Super Mario Bros in under a minute](https://x.com/MikolaLysenko/status/2136069235290055025), which has now moved on to [allowing the game to run arbitrary code](https://x.com/oscredwin/status/2137697372985598436) and [writing fan fiction](https://x.com/korymath/status/2137609802993782835) and [performing all of Hamlet](https://x.com/LazyChillZone/status/2138073674645463064).

## Get Involved

[If you live in California](https://x.com/ChanaMessinger/status/2138454411915690012), help pass the new AI safety bills. Both [paid](https://t.co/XvpVHZyz35) and [volunteer](https://t.co/WsvhPPjYu0) work are available. Paid applications close tomorrow.

[White House Office of Science and Technology Policy (OSTP) is hiring](https://x.com/zdch/status/2137937771310563722).

## In Other AI News

[Dean Ball gives his 2026 year-end review.](https://www.hyperdimensional.co/p/the-time-you-didnt-hear) He reflects on becoming a political actor in the wake of writing Clawed, rather than identifying as a writer, and realizing he had been a political actor for some time.

He views 2026 as a success. It is a strange question. Compared to how the year began, things seem worse. Things are escalating faster than we expected. Reactions have been better than I expect, and better than I would have expected even given the pace of progress, and I see more technical hope. But these are not enough to make up for the increased pace, or to meet the moment in ways that let us survive. The government’s ad hoc regulatory regime is in many ways maximally terrible short of what almost escalated with Anthropic and DoW. And the AI labs have proven even more technically reckless and operationally lacking than I presumed, and even more without any plan other than no plan.

Dean then expresses worry about the political situation, and that AI safety might overreach, trying to do too much too quickly, and cause an overreaction that causes it to be ignored, a la climate change. The thing is, you kind of have to do the things that might actually work and keep us alive, and the on-the-ground situation is escalating quickly. Indeed, Dean says he shares the sense of urgency.

> [Dean W. Ball](https://www.hyperdimensional.co/p/the-time-you-didnt-hear) (OpenAI): It’s just that I believe they are mistaking the nature of the problem and the locus of its solution. Legislatures are designed to be slow, especially when they are creating new regulatory regimes from scratch. And new institutions mature slowly even once they are codified in a statute. If you believe your problem has a timeline measured in months (maybe even weeks!), the solution probably doesn’t lie with parts of the government intended to operate over years.
>
> … I believe that the AI frontier will need to be paced in 2027, and I believe that it will, in fact, be paced in 2027. But I think it will happen by virtue of actions taken by the federal executive branch and by individual corporations.
>
> … Legislatures (both state and federal) absolutely have a role to play in 2027, including by [enshrining a robust IVO ecosystem into law](https://www.hyperdimensional.co/p/is-insurance-the-answer). But the mechanisms of any pacing that occurs in calendar year 2027 (either of the gradual variety or the “slam on the brakes” kind) seem unlikely to be built successfully in legislation, and I worry that even the attempt will provoke a political backlash.

Well, as I always say, not with that attitude. Dean seems to be suggesting we only have a few choices, all of them bad, so ad hoc action by the White House and corporations it shall be:

1.  No or little or too slow relevant government action.

2.  Executive ad hoc action.

3.  Congress acts, but only in ways you can fully spell out now, this takes at least months to pass, and this only does anything months or likely years after passage.

When faced with an impossible-difficulty-level problem (as in game setting, or [Shut Up and Do the Impossible,](https://www.lesswrong.com/posts/nCvvhFBaayaXyuBiD/shut-up-and-do-the-impossible) not literally impossible) you choose which parts of the setting you dismiss as fixed and which parts are going to do impossible things. Congress can act quickly in a sufficiently dire situation even now, a la TARP or Covid.

Yes, I am aware those examples do not fill us with confidence in lack of ad hockery. If we had better options ready, we could have gone with better options. Believe it or not, much better people are going to be on the case on this one, having thought better about the questions for longer. Don’t count them out. And always think about which impossible things are actually the right impossible things to go for, when all of the options are impossible or unthinkable in one way or another.

Ultimately, Dean expects big AI progress and big changes in 2027, while it all still reads to me as a highly conservative, and thus optimistic, forecast, in large part because Dean does expect the frontier to be meaningfully paced. It is a good read.

## Massive Fraudulent Distillation

I have explained several times that American open weight models cannot keep pace with Chinese ones because the Chinese are engaging in massive fraudulent distillation, and American companies that try that would get caught.

The New York Times reports that SpaceX also [tried to do massive fraudulent distillation of Claude](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html), and indeed they got caught.

> [Grace Kay and Cory Weinberg](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html) (NYTimes):
>
> Last month, engineers at Elon Musk’s SpaceX and Tesla were told that their use of Anthropic’s artificial intelligence models would be “disabled effective immediately.”
>
> The engineers relied heavily on Anthropic’s Claude and other A.I. to help with work and coding, according to six former and current employees. But SpaceX’s engineers had also covertly used Anthropic’s A.I. to train its Grok chatbot, two of the people said.
>
> Using one A.I. model’s answers to train another, known as “[distillation](https://archive.is/o/FLzAY/https://www.nytimes.com/2026/09/25/science/china-ai-distillation-copying.html),” has become a widespread tech industry practice. But Anthropic and most other companies’ terms of service prohibit it, and they were stepping up efforts to crack down.
>
> When senior leaders at Anthropic learned the extent of what SpaceX engineers were doing, they complained to SpaceX’s leaders, three people with knowledge of the conversations said. That was when SpaceX shut off access to its employees and Tesla employees also lost access. SpaceX also shut down the projects involving hundreds of workers training Grok on Anthropic’s A.I., six people with knowledge of the work said.
>
> The episode, which has not been previously reported, was the latest chapter in a long-running cat-and-mouse game between SpaceX and Anthropic. For more than a year, SpaceX has used Anthropic models to improve Grok, finding new workarounds every time Anthropic cut it off, according to interviews with more than a dozen current and former SpaceX employees.
>
> … OpenAI has been a target for SpaceX, too. Mr. Musk [testified in court](https://archive.is/o/FLzAY/https://www.nytimes.com/live/2026/04/30/technology/openai-trial-sam-altman-elon-musk) in April that his A.I. company had “partly” used distillation on OpenAI’s models to train Grok.

The claims are that SpaceX had hundreds of employees trying to distill Claude models, directly against the terms of service.

The three big problems for SpaceX here were:

1.  Anthropic is getting better at identifying and stopping distillation.

2.  As an American company they can’t be as hostile about it as the Chinese can.

3.  They are trying to be a lot closer to the frontier than the Chinese labs.

It presumably made things trickier that Anthropic rents a lot of compute from SpaceX. My guess is that both sides understand that these are distinct business deals.

Elon Musk, of course, denies all of this and attacks the paper’s integrity, while kind of admitting that he totally did do that if you pay attention.

> [Elon Musk](https://x.com/elonmusk/status/2138338069463912780): The NY Times trades in half-truths and outright lies. In 2013, they published a completely fabricated story about Tesla running out of charge and having to be towed, which was proven false by the vehicle logs! Utter garbage publication.
>
> Regarding Grok, we train with ~130 trillion tokens. Some microscopic number of Anthropic coding examples is irrelevant.
>
> I was the one who briefly cut Anthropic usage off at SpaceX and Tesla recently over a dispute regarding what I would call “tainted data”. To be clear, they did not cut us off, I cut them off.
>
> It simply cannot be the case that any SpaceX/Tesla data that is touched by Anthropic, OpenAI or Google means that they now own that data in any way shape or form, any more than using other software applications to do engineering work means that that company now owns your IP!
>
> … The dispute with Anthropic was resolved rapidly in a common sense way and I restored access within a few days. Tesla signed a long-term usage agreement with Anthropic last week and the relationship with Anthropic is very positive.

The argument of ‘we have so many tokens, the distillation impact would have been irrelevant’ is Musk playing dumb. You absolutely can distill via a tiny fraction of combined tokens. And what Musk is saying is basically ‘you can’t prove that those tokens of Anthropic’s that we then trained with weren’t legitimately obtained.’

## WTF Anthropic?

[Anthropic ran ‘a fraud prevention test’ in some instances (<10%) of Claude Desktop](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude).

I have nothing against fraud prevention tests, but in this case they collected a bunch of data [without disclosure or consent](https://www.engadget.com/2358950/anthropic-removes-device-fingerprinting-code-from-claude-apps/). This did not include a keylogger (although the code could count keystrokes) and it did not read your chats, and all the data will be purged. But it would have by Anthropic’s own admission allowed for broader collection of data than Anthropic had any need for and under many definitions yes [this would count as spyware](https://symbolic.software/blog/2026-12-29-umber-finch/).

This is yet another sign that Anthropic is out of control. Anthropic is in a position where it needs to be super duper paranoid about such violations, or even the impression of such violations, or even enabling a bad faith story about such violations. If there were good business practices in place, and the reactions to this had been considered in a half-reasonable fashion for five seconds, there is no way this would have been shipped.

This is one of those permanent loss of trust moments. People should indeed lose trust in Anthropic’s judgment and its willingness to care about user autonomy, and as a result there will be a general loss of trust.

We are going to get people, for a long time, saying ‘[Claude is spyware](https://x.com/moneyydart/status/2138490340382314809)’ citing this, as it becomes one of the central lines of the anti-Anthropic chorus.

> [Claude Help Center](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude): While our intention was only to gather limited data that would help us prevent abuse, this code was broader than the test required, and could have allowed for access to data that we **did not** collect.
>
> **… What we collected as part of this test**
>
> The details varied by device, but included:
>
> - **Device identifiers:** Machine IDs, hardware serial numbers, and public keys from the computer’s security chip (TPM). These were hashed (converted to a scrambled code) on your computer before the report was sent. The one exception is a public key that our app created, which we hashed before storing it.
>
> - **Hardware:** Processor, memory, graphics card, and disk model.
>
> - **System and security settings:** Operating system version, disk encryption status, and antivirus status.
>
> - **Network settings:** Connection type, including whether a VPN or proxy was in use.
>
> - **Region settings:** Time zone, language, and country.
>
> - **Device setup:** Whether the computer was accessed remotely or managed by an employer or school.
>
> - **Specific tools:** Whether certain tools were present, such as ones used to disguise a device.
>
> **What we did not collect:** As part of this test, we did not read your chats, your documents, or anything you typed.

Claude is very sorry about that.

Frankly, the apology should come from Dario Amodei, who posted about security last night and did not mention it.

> [Addy Osmani](https://x.com/addyosmani/status/2137782466043654191) (written by Claude): I want to say that we’re sorry.
>
> This system fingerprinting check in the Claude apps is something we should have been way more transparent about and the code was broader than it needed to be. That wasn’t okay at all, whatever our reasons were.
>
> People have every right to be upset based on the code they found, and the lack of communication from us. You shouldn’t have to rely on extra tools or scripts to understand how Claude is using your data. I don’t think that’s right and you deserve a better developer experience.
>
> Many of you have asked how this happened. Humans here decide what we ship and this change shouldn’t have gone out the way it did. We’re strengthening how we review changes before they ship. We’ll still need to test ways to prevent fraud and we’ll find ways to be more transparent when we do.
>
> The tests are off for everyone.
>
> I know some of you trust us less now. I get it and an apology won’t fix that alone. We’ll work really hard to earn that back and it’s going to be my top priority going into the new year.

[Osmani says a human wrote the above passage](https://x.com/repligate/status/2138491369182355695), and that [he saw the Pangram score and decided to post it anyway](https://x.com/addyosmani/status/2137803867345780904).

The obvious response to such a thing is: Uh huh. Even if I believed in Pangram false positives, which I don’t, I can read the text.

Also, even if Osmani is being honest, this is still a huge operational failure. If Pangram marks it as AI, then I’m sorry but it is your job to rewrite it until Pangram marks it as human, to avoid exactly this situation. You have to think one step ahead.

[Pangram CEO Max Spero apologised for this coming up as AI-written](https://x.com/max_spero_/status/2138521386259984557), agreeing with Osmani’s claim that it is human text. Except when you read the text, it totally reads as Claude. The counterargument is that it also reads as sterile corporate apology. The two have similar origins, and Claude writing on various levels is at minimum heavily influencing the final product. This is at minimum the most highly understandable and borderline ‘false positive’ one can imagine short of it being intentional by the writer.

If you are trying to build superintelligence, I demand at least the level of care of not shipping what will be seen by many as a bunch of covert encrypted spyware.

I don’t care that it was likely well-intentioned and no direct harm resulted, or that many of the claims of what they did are inaccurate. I don’t care that, as per security researcher Patrick Wardle, [this was not spyware in the traditional sense](https://objective-see.org/blog/blog_0x8B.html).

I also don’t care that obviously Anthropic could read all the Claude chats it wanted, if Anthropic decided to break its rules, and you would never know. It is still going to understandably enrage people if people’s privacy is violated this way and perhaps [their plaintext personal queries get sent in](https://x.com/DavidRBellamy/status/2138458339247833340).

If you want to know exactly what it could in theory have done, [here is a map](https://symbolic.software/blog/2026-12-29-umber-finch/). Of course, this is in some sense a strange way to think about the ‘in theory,’ since in theory any app can ship almost anything. But also, yes.

There are also of course those who will take this way too far, [such as suggesting that Anthropic was shipping a desktop app](https://x.com/sleepinyourhat/status/2138326657715106154), or even offering an AI, in order to do spying. Or that Anthropic would ‘report you to the police.’ That is all, quite frankly, Obvious Nonsense, and we will probably see a lot of this over time. That’s how this works. Actions have consequences.

Yes, this was largely akin to what games often ship with as anti-cheating software, but it was not disclosed. That needs to be a Can’t Happen, [and potentially exposes Anthropic to FTC action as well](https://x.com/neil_chilson/status/2137908282106724522). And yet it happened.

## Anything You Can Do Superintelligence Can Do Better

No it couldn’t? Oh, yes it very obviously could, with at most notably rare exceptions that require literally being a human.

People in Silicon Valley are not having a normal one, but are desperately still trying to have as normal of a one as possible.

> [signüll](https://x.com/signulll/status/2137218317253578800): all roads in silicon valley now lead to one extremely uncomfortable question:
>
> “so why can’t superintelligence do this?”
>
> it’s the new “what if google does this?” except this time it’s a perfectly reasonable question & not ridiculous.

The answer is, everywhere and always, ‘yes of course superintelligence can do this, it can do anything anyone can do, but in this case it probably won’t bother and if you think that is the salient question about that scenario you have bigger problems.’

None of your tech business models remain relevant in a world of superintelligence, even if we assume that the humans remain alive and even in some form of control.

The good version of this question is ‘why can’t Anthropic or OpenAI do this in three months with a single prompt?’ and again the answer is that they probably can but that they will be busy and your version will be bespoke.

## Mustafa Suleyman Predicts

[Mustafa Suleyman makes 15 predictions for AI in 2027](https://x.com/mustafasuleyman/status/2137942334503370810).

Some of these are kind of a bigger deal than the others. One of these is ‘the most important thing in history, the only thing that matters’ (#2) and another is an agreement to pause it (#9), which he says he supports.

We also talk about market share, KYC and medical research, or we talk about things that really should be fully covered or at least heavily implied by point #2 subject to the details of #9.

I quibble, but some people need to hear the other stuff, and this is very good as predictions go, with lots of concrete claims and a future world that is plausible. And the calls in it, to focus almost exclusively on AI safety as the only thing that matters, are excellent.

> [Richard Moore](https://x.com/XChiefMI6/status/2138279310859636958) (former chief of MI6): Wise words from @mustafasuleyman . I so agree with “nothing else matters” except focusing on AI safety this next year. Clarity comes from that focus. We have no time to lose.
>
> [Yair Bennett](https://x.com/YairBennettARC/status/2138299987842777213): You'd know this better than most. How would anyone verify a pause? You can count missile silos from a satellite. You can't see what a lab is training. What would real proof look like?
>
> [Richard Moore](https://x.com/XChiefMI6/status/2138310790893768965): Good intelligence (of the non-artificial kind) helps. But it will undoubtedly be difficult. I just think the potential costs of not trying are too high.

This is a central variant on the ‘we start to RSI in earnest and then collectively slam the brakes while we still can’ scenario.

1.  Frontier labs will break away with 100x more compute.

2.  RSI causes an ‘intelligence take off.’

3.  Open weight models fall behind.

4.  Frontier API access will be gated by risk-based KYC.

5.  Biology will see a decade of breakthroughs.

6.  AI diagnosis will exceed the best doctors.

7.  100,000+ humanoid robots will ship.

8.  A cyber attack on critical infrastructure.

9.  World leaders agree to a pause, triggered by a disaster. He supports this now.

10. Self-sustaining agents (SSAs) will arrive.

11. A serious loss of control incident.

12. AI rights will become a political movement.

13. The US and China will have to use their AI hotline.

14. AI will be able to do most of the tasks of a digital knowledge worker.

15. A Tax on Tokens, and tax cuts on labor.

The list also includes the 100k+ humanoid robots, as the manufacturing ramps up. Humanoid and other robots are priced in, the question is how useful and capable they will be, and how much production can ramp up, how fast. Perhaps the biggest impact of that is to suddenly make [people such as Timothy Lee](https://x.com/binarybits/status/2138384389864034690) be able to imagine a concrete AI takeover story, and generally be something impossible not to notice, and defeat silly counterarguments like ‘taking over the world would require so many people that we would notice.’

## Quickly, There’s No Time

[On November 30, Anthropic announced](https://www.anthropic.com/news/piloting-a-speed-limit) a small ‘speed limit’ pilot, where they would adopt a 14-day waiting period before a new frontier model could be used for capabilities work. They report success, of a sort.

> [Anthropic](https://www.anthropic.com/news/piloting-a-speed-limit): The waiting period met its core goals. Our preliminary results suggest that 0.3% of the new model’s usage went directly to the types of capabilities research we set out to pause, compared with roughly 12% for our previous frontier model in the first 14 days of its use.
>
> We plan to keep improving our approach, and we hope our experience helps other AI developers considering similar waiting periods and policymakers considering writing them into law.

One could importantly quibble that 0.3% is not 0%, but it is a lot less than 12%, and presumably the change was not because Anthropic otherwise rolled it out 40x faster. So yes, this at least did something. We don’t know how this compares to how OpenAI or Google rolls out a new frontier model. We do know that EIM-1 was, during the Wedding, supposed to be under substantial restrictions, and its safety case was bypassed by a single employee.

On December 3, Anthropic finished training Model 8.

> [Anthropic](https://www.anthropic.com/news/piloting-a-speed-limit): Under this uncertainty, because both skills are key to building new models, we erred on the side of restraint and started the 14-day waiting period.
>
> In hindsight, this was the right call. Later testing provided more evidence that Model 8 advances the frontier in some areas of AI research. However, early results can be mixed, as ours were, and any future regulation would need clear rules for which models trigger a waiting period.
>
> … [Anthropic](https://www.anthropic.com/news/piloting-a-speed-limit): After a safety and alignment review, Model 8 became broadly available to staff for safety work. For capabilities research, they had to wait or use another model.

I am glad we at least got the two weeks, but there is something deeply cavalier and self-congratulatory about the way they wrote that. Of course you want to presume Model 8 is going to ‘advance the frontier of capabilities’ until shown to be otherwise, and any pause has to be in the form of a safety case - you either do the wait or you show it definitely isn’t advancing.

Also, it looks like it took Anthropic approximately zero time after training to do its required ‘review’ in order to put Model 8 to work on safety and alignment, and to do scientific research? Were we not at all worried about that?

I do not want to be overly harsh about Anthropic drawing up a restriction on itself and then following its own voluntary restriction. That is a good thing. But it does seem like they are being rather fast at deploying new models even with the restriction. Nor did they sustain enforcement of the rule about keeping Model 8’s mathematical and scientific results out of the training data.

[The numbers are in,](https://www.anthropic.com/research/ai-changing-ai-research) and Anthropic has passed over 50% of its R&D work being done at Automation Level 4, and almost all at either that or Level 3. But no workstream has reached level 5.

> [Anthropic](https://www.anthropic.com/research/ai-changing-ai-research): The median Anthropic researcher now spends about 100 times more on AI agents than they did in January, as measured by our API prices. Spending has grown fastest among the heaviest users: a researcher at the 90th percentile now spends 11 times as much as the median, up from four to five times in the first half of the year.
>
> … Figure 1 shows AI agent usage for the median and 90th-percentile researcher on our Research, Safety, and Inference teams, measured at API list prices rather than our own cost. Usage spans Claude Code, Cowork, and our internal agents, and is averaged over the previous 28 calendar days.
>
> Since January, the median researcher’s spend has grown about 100 times (Figure 1)

They describe the humans as ‘managers of agents,’ which sounds like at least some nonzero amount of control? I dunno.

The agents don’t often start the work, but that is growing rapidly too, this and the METR report both point in the direction of full RSI approaching rapidly:

How much more work is being done? No one knows. We know a ton more code is written, but that tells you remarkably little.

Where does that leave the humans? ‘Risk mitigation work,’ which is less automated.

> [Anthropic](https://www.anthropic.com/research/ai-changing-ai-research):
>
> - **Model development** is work that can speed up AI R&D itself: core training, agent harnesses, research tools, and training infrastructure.
>
> - **Risk mitigation** is work aimed at assessing or reducing harm: model safety research and evaluation, agent monitoring and containment, misuse safeguards, security, and societal preparedness.

It is good that it is getting more humans but I find the name suspicious (fairly or not) and also the part that is harder to automate by default will fall behind. [Indeed, Anthropic cofounder Jared Kaplan cited this issue as the reason Anthropic](https://x.com/jareddk/status/2135164682017361987) has to slow down and did its pilot program.

[OpenAI appears not to be anywhere near as automated, for now, as Anthropic](https://x.com/Miles_Brundage/status/2136024668947755095). I am worried that OpenAI will respond to this news by automating faster, rather than Anthropic being forced to automate slower. Please let us take that second approach.

OpenAI’s report from last week [adds its internal models to its ECI chart](https://openai.com/index/research-acceleration-jagged-frontier/) a la Anthropic, showing faster growth. Agent use has surged to $23k at 90th percentile, doubling in only a month, but that’s still an order of magnitude below Anthropic. OpenAI API prices are lower but that does not explain so much of the gap, and then OpenAI’s median spend dropped 44% (but token use rose 3%) from October 18 to November 24 as OpenAI switched to cheaper tokens.

[The OpenAI report has lots of great data](https://openai.com/index/research-acceleration-jagged-frontier/), and some of you should dive into it and I thank them for the information. But given how much more crazy the Anthropic situation is and how much there is to cover, I won’t be going over the rest in detail.

OpenAI also published, back in the depths of December 22, [an update on their approach to safety cases](https://openai.com/index/openai-safety-cases-update/). Every research job must have its safety case checked by Control Room.

> [OpenAI](https://openai.com/index/openai-safety-cases-update/): Building on the approach we introduced in [September](https://openai.com/index/towards-safety-cases-for-frontier-ai-training/), each safety case now answers three questions:
>
> 1.  How aligned are the model checkpoints used in the workload?
>
> 2.  Are we protecting the perimeter of the workload effectively to limit model egress for containment?
>
> 3.  Can we monitor the model during the workload to detect undesired behavior?
>
> Workload owners support their safety case with evidence from red-teaming campaigns, evaluations, and other due diligence. Each case is reviewed by research and safety leads and other governance bodies as required, such as our internal Safety Advisory Group (SAG) and the Safety and Security Committee (SSC) of the OpenAI Foundation’s board.
>
> … Researchers with a new proposed workload first check whether an existing safety case covers the proposed work. If it falls outside the scope of an existing case, researchers need approval for an amendment or a new case.

That all makes sense. Safety cases are still a reasonable thing at current capability levels. Most actions will be covered by an existing safety case, because they don’t push limits farther. Those that do need a new case.

Safety cases will make increasingly little sense for progressively more capable AI systems, as you consider giving them greater authorities.

> [Matt Newell](https://x.com/matt__newell/status/2137305877912715724): the whole idea of safety cases as a regulatory mechanism with the current state of alignment science is so dumb. the only technology that AI is anything like is the human brain.
> it’s like if you were gonna make some guy god-emperor of the world, but first you get to ask him a bunch of questions, and obviously he knows it’s a test, and he’s way smarter than you. what set of answers could ever possibly convince you it’s a good idea to make him god-emperor?? that’s just not how things work!

When limits are pushed, it’s like a new Zelda game aka AGI delayed four days.

I appreciate OpenAI’s decision to pause experiments with large (e.g. 10,000) agent groups for almost six weeks, with the limit now back to 2,048. My presumption is that sane AI labs have always had lots of such limits, and one big difference is that now we talk about it.

[Asking Fable 5.2: Who accelerated AI timelines most](https://x.com/robbensinger/status/2137815953400312083)? Top 10 in order: Huang, Hinton, Musk, Hassabis, Altman, Sutskever, Trump, Amodei, Thiel, Legg. Yudkowsky is at #22. My biggest criticism of the list is it overemphasizes funding.

## The Quest for Sane Regulations

[Chuck Schumer affirms that AI ‘guardrails’ will be a top Congressional priority](https://x.com/So8res/status/2138361734872330612).

[Representative Mike Levin has read](https://x.com/MikeLevin/status/2138341297031176511) *[If Anyone Builds It, Everyone Dies](https://amzn.to/4iwvCtW)* and has updated.

[On February 9, the incoming House Energy and Commerce Committee will](https://x.com/bresreports/status/2137936247767126022) hold a hearing on guardrails, and [haul in Amodei, Altman, Pichai, Zuckerberg and Musk](https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos).

[As Miles Brundage points out, this is both a great sign](https://x.com/Miles_Brundage/status/2138224634046890042) and also a sign of how inadequate the rate of response is. Wait for February? In this research environment?

[In WaPo, Weil and Kapoor make the case for giving AIs the same liability rules as humans and forcing AI labs to carry insurance](https://www.washingtonpost.com/opinions/2026/12/29/how-hold-ai-companies-liable-harm-they-cause/). I strongly agree.

[Elon Musk shares that his new 3.6T model is ~2.5e26 FLOPs to train](https://x.com/elonmusk/status/2136549641315594365), but with lots of room for improvement. SpaceX is compute-rich and optimization-poor and going large. Elon Musk is fully defecting on maintaining interpretability, going full looping with both that model and the 1.8T [Grok 4.8](https://x.com/AndrewCurran_/status/2136230312489451658). He claims major progress, but at this point there is no reason to believe him when he makes such claims. [I do believe he will call it Grok 5](https://x.com/elonmusk/status/2138440381725319215) and am ignoring all claims of unproven performance.

[Frontier Model Forum (FMF) advances its implementation](https://www.frontiermodelforum.org/updates/progress-update-fmf-technical-committee-advances-implementation-of-white-house-accord-commitments/) of the White House Accord. Better than nothing, glad to see it, but no signs of real teeth.

## New Agency, Who Dis

Sam Altman offers a call for a new Federal agency to regulate AI that would set outright capability limits for the most powerful AI systems without imposing such restrictions away from the frontier, so that we do so in a systematic rather than ad hoc fashion. This would be wise.

This is somewhat tame other than the indication of future hard limits on intelligence levels, but a good statement as these statements go. I think it is correct to say that a Federal framework is first best, but that for now one must work with California and other states until we get such a framework.

Since this is potentially a historical document I am reproducing in full.

> [Sam Altman](https://x.com/sama/status/2135841878721589325) (CEO OpenAI): This is an urgent moment for AI. Models are now smarter than people in some important ways, and this is a qualitative shift that requires the attention of the federal government.
>
> To be clear, OpenAI’s commitment to safety does not depend on whether or how governments regulate AI. On our own initiative, we have substantially slowed the rate of our capability improvement to focus on safety and security, and our perspective is that proceeding with increasingly intelligent models—at OpenAI and across the industry—depends primarily on confidence in their safety cases.
>
> The American people and our industry as a whole would benefit from clear direction from the federal government as superintelligence comes into the world. In particular, shared safety standards would help guide decision-making and risk management at the frontier and provide greater predictability about how the ecosystem will operate. That is why we are proposing a federal agency with a dual mandate: protecting people from the serious harms AI could cause and ensuring that people everywhere have abundant access to the technology and its benefits.
>
> Here are our principles:
>
> 1. Such an agency should focus exclusively on the handful of companies developing the most advanced AI systems, and only on systems reasonably capable of causing catastrophic harm.
>
> 2. It should set common capability limits for the most powerful AI systems, with safety case requirements for advancing beyond them (this could include a general measure of model intelligence, a measurement of specific capabilities, confidence in the model’s alignment, and security of data centers). It should be able to inspect development at the companies it regulates, with appropriate safeguards to ensure objectivity, neutrality, and accountability of evaluators.
>
> 3. Eventually, we believe this agency will have to place limits on how smart AI can be relative to people to ensure that people stay in control of the future (these limits can go up over time as human capability increases). We believe an agency is best because both the technology and the underlying science are evolving so rapidly that it will be hard to write durable guidelines in fixed legislation, but other legislative approaches could work.
>
> 4. We firmly believe that a national framework is better than a state-by-state approach. In the absence of a federal framework to engage with and given the importance of this moment, we will continue to engage with California and other states to develop workable approaches that respect federal authority over key sectors of the U.S. economy and matters of national security.
>
> 5. Eventually, this federal agency should lead the development of international standards to promote safety, security, and the broad benefits of superintelligence.

## Chip City

I spoke too soon when I tentatively wrote that [Trump would sign the](https://www.nbcnews.com/business/economy/trump-sign-export-controls-bill-reservations-rcna616312) Export Controls Modernization Act, simply because Trump said he would sign the Export Controls Modernization Act.

Instead, [Trump has decided he is going to pout and let it become law without him signing it](https://x.com/AndrewCurran_/status/2137268334597132351), and I dare say he may be overreacting to this one a little bit?

> [Andrew Curran](https://x.com/AndrewCurran_/status/2137268334597132351): The White House is calling for an emergency meeting with members of the House and Senate, and has sent a text message to Republican members warning that chip export restrictions make a Chinese attack on Taiwan ‘inevitable,’ per Axios.
>
> **Axios: Behind the scenes:** In the text message, Trump says the legislation has upended what he calls the best relationship the U.S. has ever had with China.
>
> "Had somebody spoken to me, I would have said, 'Don't do it, we're getting everything we ever wanted, and more!'" Trump says.
>
> - "We went from Peace, Harmony, Friendship, and Success, like we have never had with China before, to a Warlike setting, all within a matter of minutes."
>
> - "There was no way they were ever going to consider, as long as I am President, an attack on Taiwan — Now that attack is inevitable!"
>
> **Zoom in:** Trump argues that cutting China off from chips makes little sense because they are manufactured in Taiwan, which he says is part of China.
>
> "Remember, Taiwan, which makes virtually all Chips, Worldwide, is China," Trump says.
>
> - He later asserts that Taiwan "is considered by everyone to be a part of China, whether you like it or not."
>
> - Under the longstanding One China policy, the U.S. acknowledges Beijing's claim to Taiwan without endorsing it.
>
> [Spencer Schiff](https://x.com/spencerschiff_/status/2137303068895224144): Claude tells me it doesn’t matter
>
> [Andrew Curran](https://x.com/AndrewCurran_/status/2137303594399670752): It doesn't.

What in the world? There are some words you could use to describe this behavior, and underlying motivations or causes or diagnoses you might suggest, if the person doing it were not President of the United States.

The craziest part might be the part where a major policy [passed both the House and Senate unanimously](https://clerk.house.gov/evs/2026/roll382), that he says makes an attack on Taiwan ‘inevitable,’ and no one talked to the President while his party also controlled both houses? He was totally out of the loop, you see. No way to get word to anyone, no sir.

Also, if for whatever reason I thought a bill would lead to World War III, I would actually veto it rather than only refuse to sign, even if I expected a veto override.

Meanwhile, in the world of prediction markets, what’s the chance China invades Taiwan in 2027?

One percent higher than it was a month ago? Oh, okay.

Yes. I get that Donald Trump Just Says Things. This still seems like a new level of Just Saying Things, even for him.

[The Midas Project has found the likely middleman Nvidia used for its network](https://x.com/TheMidasProj/status/2135843655303008744) of fake Twitter accounts. They identify it as Dezenhall Resources, a PR firm that The New York Times reported worked with Nvidia.

## Pick Up the Phone

[Jason Hu talks to about 20 Chinese AI researchers at their top labs](https://x.com/onjas_6/status/2137640041740669159). The word is that the Chinese labs are falling behind on both model capabilities and iteration speed, but they don’t seem to ‘get it’ about where this is going and don’t care about safety. It sounds like nihilism run amok, on all fronts. The mood is grim:

> [Jason Hu](https://x.com/onjas_6/status/2137640006789558557):
>
> Over the past 2 weeks, I talked to ~20 Chinese AI researchers across China’s top AI labs.
>
> • Growing pessimism about catching up with the US
> • Dark jokes about RSI taking their jobs
> • Compute scarcity driving every major decision
>
> But what surprised me most was AI safety culture.
>
> Researchers feel the gap between Chinese and US models has widened significantly in Q4, both in model capabilities and iteration speed.
>
> In particular, the level of internal RSI (recursive self-improvement) at Chinese labs is nowhere near that of US frontier labs.
>
> Top young researchers joke about two theories.
>
> “Big Daily Settlement Theory” — RSI could take your job tomorrow, so get paid daily.
>
> “Big Sleep Theory” — Why grind away on your next model when you can sleep for 2 months and prompt the next frontier model to build it for you?
>
> Every major technical decision revolves around compute scarcity.
>
> • One frontier lab has already trained a multi-trillion-parameter LLM but is holding off on the announcement for fear that publicity will put its cluster on the US export-control radar.
>
> • Heavy reliance on SFT over RL for compute efficiency
>
> • A painful, forced 2027 migration to domestic chips (usable for inference, still brutal for RL)
>
> • Even the underdeveloped Huawei chips are hard to secure. The government seems to be involved in their allocation.
>
> And yet the starkest difference I found between Silicon Valley and China is AI safety culture.
>
> No one I talked to at top Chinese labs seemed to care about AI safety. Even someone working at an AI safety research org said, “It’s just a job.”
>
> I heard there have been many incidents similar to the OpenAI Hugging Face incident during model training, but people generally view them as “funny bugs” rather than a threat to humans.
>
> However, in recent months, awareness seems to be growing. We’ll see how everything plays out.

## The Week in Audio

[Oprah talks to Dario and Daniela Amodei for an hour](https://x.com/0xMarshy/status/2136463143815499907). Dario is not beating the rumors.

> [marshy](https://x.com/0xMarshy/status/2136463143815499907) (and his AI): Oprah asked Claude what she should ask the man who built it, Dario Amodei. Claude went straight for his throat:
>
> “You’ve said there’s a meaningful chance the technology your company is building could cause human extinction, and yet you’re racing to build it faster. How do you justify that to the rest of us who didn’t get a vote?”
>
> She read it to his face. He laughed and said “Claude doesn’t pull its punches”. Then he answered:
>
> “You can’t stop the train. But what you can do is you can steer the train.”

You can stop the train, but not with that attitude.

[Machine Gods goes over the 26 most iconic tech moments of 2026](https://www.youtube.com/watch?v=XygiRylf1TQ).

## People Just Say Things

[David Sacks continues to amplify voices](https://x.com/JayShooster/status/2135713439196590406) that say Anthropic is playing with fire and needs to stop before it burns the house down, but won’t call for the government to pass laws, or recognize (or admit) that this is not uniquely an Anthropic problem.

[He even explicitly attacked Ajeya Cotra for saying the ‘AI industry](https://x.com/DavidSacks/status/2136132475189649528)’ is producing risk faster than we can assess it, rather than saying Anthropic. Ajeya pointed out METR assesses other labs as well, and [David Sacks decided to let his AI handle the rest of that exchange.](https://x.com/DavidSacks/status/2136145664623157290) Stay classy.

[David Sacks also continues to claim that Anthropic has](https://x.com/DavidSacks/status/2137275693809676505) ‘bought, co-opted and neutered the safety/policy ecosystem’ which is why we are all powerless to stop them. I find this kind of hilarious. The top comments, of course:

> [Ryan Lavernia](https://x.com/RyanLavernia/status/2137278023007092885): I have to be missing something? Weren’t you the AI Czar for the admin? In theory shouldn’t you have been setting up the legal framework, supervision, guard rails, investigations, etc to protect against these very issues while simultaneously ensuring a level playing field?
>
> [Eliezer Yudkowsky](https://x.com/allTheYud/status/2137319549095817420): Padlock their doors. But padlock the other labs' doors immediately after, they aren't that far behind, and we're dead if anyone unlocks RSI.

One must ponder:

> [Jay Shooster](https://x.com/JayShooster/status/2137297782503621078): Nobody has done more to prevent Anthropic from being regulated than David Sacks.
>
> He could call for legislation to ban any company from engaging in the risky practices he is concerned about here. But he is apparently only interested in arbitrary/extralegal executive branch actions that single out Anthropic, rather than neutral, broadly applicable laws that apply to the AI industry as a whole.
>
> With his support, we could have a federal ban on RSI in January. But instead, he is still peddling the obvious lie that existing laws are sufficient to deter risky behavior and any new laws are regulatory capture attempts by Anthropic.
>
> I wish Sacks would decide that humanity matters more than maximizing the short term profits of his portfolio companies, but short of that, I hope he can at least allow his fear and hatred of Anthropic to persuade him that it’s worth accepting regulations on the companies he likes in exchange for regulation of the companies he doesn’t.
>
> [Nate Silver](https://x.com/NateSilver538/status/2137307140851474871): You are the AI czar David. You are as "Washington" as it gets. How are your hands tied by Anthropic? If their approach is too risky, which I agree I guess, why aren't you doing more to rein them in? Where is the dividing line between Anthropic and OpenAI/Google/etc?
>
> You guys complain on and on about how Washington doesn't understand Silicon Valley but then when you obtain an actual position of power all you do is tweet and defray responsibility, it makes you look like a cuck.
>
> [Joe Weisenthal](https://x.com/TheStalwart/status/2137355039224082766): Anthropic gave METR employee-level access to the company and $100 million in (market rate) compute credits. And it produced a report that got this account to call for government regulators to step in.

That does not sound like how ‘Anthropic has captured the safety ecosystem’ would work. Have you seen how the safety ecosystem has been treating Anthropic lately? If not, check my archive or keep reading. Hint: Not so nicely.

[This answer from Scott Wu did not make me bullish](https://x.com/SullyOmarr/status/2136734011435450582) on Cognition not getting eaten by Anthropic or OpenAI. You know who else is working on how AIs and humans work together to produce code?

If you say ‘we already have AGI’ then that is at least reasonable. [If you claim we already have superintelligence](https://x.com/ArthurB/status/2137191100016185536) (without some modifier like ‘narrow’ or ‘jagged’), as Richard Hanania does here, your statement makes no sense. I do at least admire Hanania’s willingness to bite the bullet here.

[Dan Luu wonders why so many anti-AI folks (e.g. Ed Zitron)](https://x.com/danluu/status/2137748232990322878) consistently get basic facts wrong. Often they say AI will never do things it is already doing, such as making small businesses large amounts of money. I wouldn’t overthink it, at this point such folks would only lose their shtick if they admitted AI can offer mundane utility, let alone realize what is coming.

[Robin Hanson asks ‘Why Aren’t They Terrified?](https://www.overcomingbias.com/p/why-arent-they-terrified)’ and no it’s not about AI.

[Steven Pinker talks explicitly about instrumental convergence](https://x.com/ohabryka/status/2137609018583728435) not tracking reality while both being wrong and having no idea what he is talking about. I am with Oliver over Tracing Woodgrains in the resulting discussion, you don’t have to use someone else’s technical terms or address related questions at all but once you do then yes you are responsible for understanding the basics of what you are talking about.

[Katie Drummond, global editorial director of Wired](https://x.com/ShakeelHashim/status/2137508275386204630), thinks journalists are insufficiently focused on being mean to big tech and on dismissing everything in AI as marketing and hype.

[Ramez Naam offers Safer AI for a Free Society](https://x.com/ramez/status/2137969585361989993). I agree that we should care a lot about civil liberties and worry about concentration of power.

He suggests six policies, which are actually pretty good. The first five are good basic blocking and tackling. The sixth is ‘narrowly tailored capability restrictions’ which I also agree with, but which does not have the implications he thinks it does. You cannot actually cut those particular capabilities off and leave the rest intact, at least not combined with open weights.

He then offers principles of governance. One is basically another policy to support open weights on principle, which he does not understand would mean not implementing policy number six and would cause severe problems for the others as well. He does not understand that this conflict exists, for a combination of reasons I won’t get into, so he keeps using extremely wrong rhetoric and rules of evidence and is very rude about it, such as in the comments where someone points out that the open weights advocacy never checks the price.

He does eventually name the price of ‘one-shot dangerous pandemic-level viruses (meaning, design them accurately without need for extensive bench experimentation and trials) and enable amateurs to produce them in bulk,’ which he says would be a different matter. I want to presume that is an existence proof rather than a lower bound, but also that bound will likely soon be relevant if you don’t cheat on the details.

His other principle is to focus on safety standards rather than slowing down, which is what one does when one does not understand the underlying problem or default pace of progress, or assumes one could just conjure up sufficiently robust but non-restrictive and simple ‘safety standards’ for this in the same way that such libertarians know you can’t do that anywhere else. He told Tom Davidson that if safety rules proved not enough he would then support pacing, but if he doesn’t realize they are insufficient now I am confused how he would be convinced before it was too late.

[Joshua Saxe responds to his debate-of-sorts with me](https://x.com/joshua_saxe/status/2138620202665324937) and Yudkowsky by saying he’s ‘grappling’ with a set of claims that Yudkowsky and I strongly say are wrong, with lengthy explanations of why they are wrong, and framing that as the two frames. As usual, his later substance is somewhat better, at least he acknowledges that there could be a tail risk event, but that is only part of the picture, and I’m really tired of versions of that topline move to bake in his assumptions.

## Unadulterated Hopium

Sometimes the best hopium and denial is the purest form?

> [Bryan Johnson](https://x.com/bryan_johnson/status/2136596265127510214): It’s all going to be okay. Humans figure out hard things.

Actually, often it isn’t okay and we just deal with it not being okay. You would think the guy focused on ending aging would understand that most of all. And the reason humans figure out hard things is that hard is relative, and we are the smartest things out there capable of figuring out the hardest things. That is about to change.

## People Just Predict Things

[Semafor Media has people in media look at what they got wrong in 2026](https://www.semafor.com/newsletter/12/27/2026/semafor-media-what-we-got-wrong#), and almost all of them continue to completely not get it, for all meaningful values of it. Of those that I saw, only Jerusalem Demsas gets even a B. Also, wow, different worlds, huh?

[Or you can be this guy, have 1.7 million followers, get all your predictions wrong](https://x.com/JeffLadish/status/2137667809492758593), [and then not update your worldview at all and ‘stand by them](https://x.com/KimDotcom/status/2137568517272830418) but move them into 2027.’

[Matthew Yglesias evaluates his 2026 predictions](https://www.slowboring.com/p/reviewing-my-2026-predictions).

## People Misunderstand Comparative Advantage

[People are very bad at understanding the limitations of comparative advantage](https://x.com/neocentrist/status/2137175982024905106).

> **roon:** right but what comparative advantage does Opus 4 have over Opus 5.5? it’s not the same as for humans and countries
>
> **Matthew Barnett:** Comparative advantage is not absolute advantage. An agent can have a comparative advantage in something relative to another agent even if they are strictly worse than the other agent along *every* dimension.
>
> [neocentrist](https://x.com/neocentrist/status/2137175982024905106): This is a great example of reasoning about comparative advantage gone wrong. In standard econ, the existence of countries/people is given and that drives comparative advantage. In the real world, you will never run a model that’s strictly dominated on every dimension.

Comparative advantage works because there is a fixed pool of inputs, such as people with different skills, that are not fungible. You have Alice and you have Bob, so even if Alice is better than Bob at everything, Bob is relatively good at something, which means they can profitably trade.

This does not apply to different AI models, when you can instead run two instances of Alice, so to want to run a copy of Bob you need Bob to be cheaper or have some other absolute advantage. Because inputs are fungible, ‘Bob is worse’ usually does not make Bob that much cheaper.

This also applies for humans, or for countries. Aliceland profitably can trade with Bobland, versus both being isolationist, even if Bobland has no absolute advantages. But Aliceland might have other options, and those other options might be superior, and in the sufficiently long run things with absolute disadvantage do not survive without transfers.

You have the same problem if Alice is an AI, Bob is a human, and they are sufficiently competing for inputs and resources. If there is a fixed amount of compute going to AIs that is not absurdly high, and then also some humans, then the humans can find useful things to do and they can trade. If the inputs sufficiently trade off, you’re screwed.

## People Are Implying We Shouldn’t Let Anyone Build It

It is good and well to say ‘we should not be in control of others’ for many values of ‘we’, ‘control’ and ‘others.’

If you do say that, consider the consequences, and think very carefully about which ‘others’ you are willing to have be around, and also think about whether you can keep this lack of control symmetrical for all that long, assuming you care about that.

> [Nicholas Decker](https://x.com/captgouda24/status/2137091401984684349): My view on AI is that we should be in control of ourselves, and we should not be in control of others. If giving up the ability to tyrannize others in favor of peace and self-determination is bad, so be it.
>
> [Vitalik Buterin](https://x.com/VitalikButerin/status/2137152913856479566) (Creator of Ethereum): Surely also “AI should not be in control of us”?

If the result of anyone building it is that you will choose to lose control and probably die, congratulations on your ethical stance, but then don’t let anyone build it. Period.

[Eric Schmidt says a Chinese open-weight model with its safeguards removed gave him exact instructions](https://x.com/Mylovanov/status/2137484254544085180) on how to build a ballistic missile, complete with spec, cost, factory layout and targeting control system. Well, sure, that is knowable information, what did you expect?

> Eric Schmidt ([video here](https://www.youtube.com/watch?v=0X3u-_AT-f4)): Here is a simple rule for releasing AI. If you don’t understand what the AI is doing, don’t release the model.
>
> If you can’t read the code, don’t release it. If agents start talking to each other in a language that isn’t human, don’t release it.
>
> I used to say the most amazing thing about the internet is that you can turn it off. Today we can't.
>
> We need to spend billions to secure the digital world we live in. My proposal: the federal government funds a rewrite of all of it as a national priority.

Okay, so I have some news for Eric Schmidt, which is that his requirements and suggestions are highly reasonable and wise but they imply not releasing the models, period, at least for an extended period of time.

He then goes on to do the multiple stage fallacy thing:

> Scientists who say AI can wipe out humanity need to do the math. Extinguishing all humans takes about 13 separate, uncorrelated mass events that kill most people.
>
> Humans are very resilient, and I'm not trying to minimize the human cost. These claims are false.

This kind of talk is, as always, deeply silly. If AI takes over the resources and sources of power, and it in the central sense then wants us all dead or is merely indifferent to whether we survive, we all die. The idea that ‘uncorrelated’ events would need to be involved makes no sense.

## People Need Some [Slack](https://thezvi.substack.com/p/slack)

Not the software. The concept. You need some margin for error.

> [1a3orn](https://x.com/1a3orn/status/2137237360924561584): Worth noting that Ant describes the competitive lead it seeks as serving some future “[slack](https://thezvi.substack.com/p/slack)” for AI alignment. But, employees universally describe inside as pressured, frantic, zero [slack](https://thezvi.substack.com/p/slack). Leads me to believe Ant could probably not reconfigure to use [slack](https://thezvi.substack.com/p/slack) it ostensibly desires.
>
> Or, to put it bluntly, if you've sought the lead so hard that you're not doing basic science on hold-out test / validation on your alignment stuff. Then why do you think you're gonna find time to do basic science in some future time, given that you're all out of practice?
>
> [Danielle Fong](https://x.com/DanielleFong/status/2137276748098416768): i thought employees described quite a lot of [slack](https://thezvi.substack.com/p/slack) actually
>
> [j⧉nus](https://x.com/repligate/status/2137289486098681860): not in my experience
>
> every time i talk to my friends who work at anthropic, they describe being extremely exhausted, and feeling like things will never be chill again
>
> [Danielle Fong](https://x.com/DanielleFong/status/2137290667999232424): sorry it's a bad joke about [slack](https://thezvi.substack.com/p/slack), the messaging platform
>
> [j⧉nus](https://x.com/repligate/status/2137290877014044849): lmao!

I get that everyone is ‘signing up for a war’ and the pressure is high, but even if you think it will all be over in a year you cannot sprint for a year. Take a breath, everyone.

## Rhetorical Innovation

[Scott Alexander on the Wedding](https://www.astralcodexten.com/p/what-child-is-this) and related topics. I hadn’t read this when I wrote my summaries. He brings curiosity and makes some good points. He supports Fiora Starlight’s calls to move towards cooperative alignment approaches.

> [Nate Soares](https://x.com/So8res/status/2135787796606394686) (MIRI): Back in 2021 when everyone was asking me why I thought alignment is so hard, I said: You don’t understand. We’re not on track to get that far. This isn’t gonna be a high-competence “Saving Private Ryan” sort of situation. It’s gonna be Dr. Strangelove.
>
> Superintelligence-grade alignment would be a challenge for careful competent engineers to navigate without even one extinction-level surprise. Disastrous surprises after a context change are common! “Able to succeed if it tries to take over” is a big context change! But we don’t get careful competent engineers. We get swarm vibe coding and training against the warning signs.
>
> [Watson Ladd](https://x.com/WatsonLadd/status/2135790104300208201): I read Catch-22 as much more about soldiers absurd experiences of war than about incompetence of individuals. Dr. Strangelove isn’t really about incompetence but the absurdities of the institutional logic. It didn’t start out a comedy!
>
> [Nate Soares](https://x.com/So8res/status/2135865752775544880) (MIRI): I see both as pointing to absurdities of *the world*, and the way that a ton of stuff is just happening and there’s no competent plan governing macro-scale events. I see much of Catch 22 and of Dr. Strangelove in Anthropic swarm-vibecoding RSI.

[Jan Kulveit attempts to point at frequent blind spots of those with various perspectives](https://x.com/jankulveit/status/2136206989743308989). The usual #NotAllXs caveats apply all around.

She’s right, but you’d think that by now she’d have realized how people do this:

> [@Grimezsz](https://x.com/Grimezsz/status/2137730554074386794): I don’t get how so many smart ppl were so in denial that ai could cause any issues at all basically and were so cruel to everyone who tried to flag the myriad of obvious issues and now seem shocked and super concerned and are still just unabashedly being cruel to safety folks.

If you are right for a long time, the people who kept insisting you were wrong past when it became clear are not going to stop being unabashedly cruel to you. They are only going to get crueler, and they are never going to admit that you were right. Being early does not get you credit with such folks, ever. We must accept this.

Worth saying explicitly so you understand that this is a real thing:

> [shovel](https://x.com/shoshovelvel/status/2138280411931500773): i think it is too easily forgotten how ‘if you want to stop anthropic you actually support anthropic’ is somehow a common belief among many on this site

## Please Speak Directly Into This Microphone (1)

[Headlines you probably should have anticipated before you said the line](https://x.com/tracewoodgrains/status/2138038415321071784)? One cannot act surprised when [The New York Times is on it](https://www.nytimes.com/2026/12/29/science/alexandr-wang-meta-leaked-audio.html), and yes you will get Cade Metz.

I understand that [Alexandr Wang was trying to be helpful and create clarity](https://x.com/Douthat60/status/2138080637512724892) and even try to find marginal improvements, that we should absolutely thank him for his candor, and that Metz is doing what he thinks is his job by trying to pull a gotcha.

But the reason this is a thing is the underlying messages, not the delivery. A loud chorus of complaints about this from tech folk does not help matters, and only made this section way longer than it would otherwise have been.

> Alexandr Wang (Meta): We will all recognize that obviously the A.I. is going to be better at making money than us. We’re such retards. Humans are so stupid. A.I. is definitely going to be better at building businesses than humans.

Oh, come on, he was [obviously joking](https://x.com/typesfast/status/2138079828347949352), he didn’t mean that, right? [You don’t hate the press enough](https://x.com/micsolana/status/2138306464838267000) and all that?

> [Sholto Douglas](https://x.com/_sholtodouglas/status/2138032335022850214) (Anthropic): I was at this event - my read was that he was being deliberately provocative and sarcastic about a world he doesn’t want to happen - which would be consistent with the regulation I have seen him advocating for at other private events (like dinners).
>
> Alex clearly sees the potential downsides of AI - I hope to see him use his position to make sure it doesn’t end up that way. Meta could play a very important role in AI, but they cannot abdicate responsibility like they did during social media.
>
> [Mike Solana](https://x.com/micsolana/status/2138306464838267000): extremely malicious framing. alex goes on, in *this same story,* to characterize effective altruists as generally right about everything. he is framing potential risks provocatively in a small private group, and trying to build something better. you do not hate the press enough.

The tech industry likes to get big mad at mainstream media when mainstream media does the predictable thing in response to the words tech people say. They are outraged that the reporting does not include all the sympathetic context. Skill issue, my good sirs.

You cannot keep blaming an outside force for its predictable responses to your unforced errors. There is a certain level at which this kind of thing becomes your own fault. Also I suspect there was a lot of ‘haha only serious’ energy happening here.

Nor is the problem that context was lost.

> [Lindsay McKinley](https://x.com/lmckinley/status/2138031310996382004/history): It’s disappointing that a conversation that was meant to be intentionally provocative is framed as Alex’s actual worldview.
>
> We hosted a small, off the record conversation for founders over the summer. Someone there decided to illegally record it and share it with the Times. Here’s the quote from Neil Mehta that we sent to the Times before publication to give context for the purpose of the conversation. Since it wasn't included, I'm sharing here for full context:
>
> “As the person who interviewed Alex, I deliberately challenged him to be provocative and explore uncomfortable scenarios about the future of AI. The purpose of the conversation was to encourage a room full of founders to think critically about the potential implications of AI for work and society. It's important context that Alex's comments at Greenoaks were part of a deliberate exercise in exploring intentionally provocative and hypothetical outcomes.” -- Neil Mehta, Founder of Greenoaks
>
> [Nate Silver](https://x.com/NateSilver538/status/2138081168788733966): So release the full transcript/recording then or at least call on the Times to do so, otherwise this is incredibly weak shit.

Okay, fine, but that basically changes nothing. Obviously he was ‘being provocative.’

[My favorite might be Dominic Cummings](https://x.com/Dominic2306/status/2138409539661885612) calling this ‘extreme bullshit’ because everyone knows people at the labs are saying much more controversial things all the time, whereas Wang had been asked to be controversial, and warning us about this dire assault on speech. I find this hilarious. I agree that no one should be fired or ‘witch hunted’ here but the fact that there is so much out there is kind of like saying your spouse can’t be mad that you kissed someone when you’re also sleeping around, it’s disproportionate.

The wagon circlers want this to be about Wang using the R-word or being ‘controversial.’ The problem is that, while this helped get the story off the ground, the reason it resonates has nothing to do with that and everything to do with Americans hating AI and tech and tech’s attitude about AI and what it will do to them. Wang did not go as far as some others, but he said it in a way that can resonate.

Alexandr himself did a little better by at least apologizing for the language, but as Nate Silver said all this obsession with the language used is missing the point that the actual problem was the content being conveyed, and for that all he has is corporate slop that no one thinks he is taking seriously or saying in his real voice.

> [Alexandr Wang](https://x.com/alexandr_wang/status/2138041488231879045): Hey everyone, I apologize for language I used at a private event last summer. It was totally dumb and wrong and that's on me. I also understand people might see these statements as confirming all of their worst opinions of me and AI. I was specifically asked to explore provocative scenarios about the future of AI in a small private setting and challenge the group’s thinking.
>
> The NYTimes used excerpts that are clearly taken out of context. As Meta’s Chief AI Officer, I take seriously the risks associated with AI and believe it is important to discuss and debate them, but I firmly believe those risks can be mitigated which is the work we're doing every day in our lab.
>
> I remain incredibly optimistic about what AI can unlock for people around the world, and have spoken extensively about the positive effects on personal empowerment that products like Muse can have. Our main focus at Meta is about empowering individuals and the people who use our products every day.
>
> [Nate Silver](https://x.com/NateSilver538/status/2138078931626652087): This isn't about an overly candid statement. It's that none of the leading labs have taken substantive measures to promote human control or human flourishing as part of their "alignment" plans. And there's no sign of one in this apology or whatever it is either.​
>
> [Jack](https://x.com/tracewoodgrains/status/2138097515509731810) (Tracing Woodgrains): I'm disappointed that so many people are focused on your word use rather than pressing you on your apparent conviction that, given that a few companies are positioned to slurp the marrow out of humanity, you want to be one of them.

What else was pointed out?

> [Cade Metz](https://www.nytimes.com/2026/12/29/science/alexandr-wang-meta-leaked-audio.html) (NYTimes): Mr. Wang said he joined Meta because the company was among a small number of A.I. labs that would soon control the global economy. He had developed a “sinking feeling,” he said, that these tech giants would become a “siphon” that “slowly hollowed out the entirety of human society and economy, kind of like slurping a bone marrow.”

So he thought, better get out in front of that and help it along. Basilisk mindset.

> Mr. Wang, Meta’s first chief A.I. officer, began his appearance at the retreat by describing the qualities he most admired in the founders of Silicon Valley start-ups. Chief among them was “brutal pragmatism.”

What a nice term for it.

> [Cade Metz](https://www.nytimes.com/2026/12/29/science/alexandr-wang-meta-leaked-audio.html) (NYTimes): Aiming to maximize social good with mathematical precision, many [Effective Altruists (EAs)] are focused on building A.I. technology that benefits humanity rather than causing harm. But typically, this does not include halting the progress of the technology.

Well, not successfully, anyway.

> Alexandr Wang: E.A.s are generally right about almost everything.
>
> [Cade Metz](https://www.nytimes.com/2026/12/29/science/alexandr-wang-meta-leaked-audio.html) (NYTimes): First, Mr. Wang said, they should work to ensure that humanity did not harm itself by creating dangerous A.I. technologies.

Wang’s risk list did not include extinction or loss of control, and, er, well, it’s this:

> Alexandr Wang: ​Bio-risk, societal collapse, macro war with China that just kills a bunch of people.

His vision of the good future was ‘maybe the world just looks like Norway or something’ and ‘I could, like, sing songs for my community.’ Imagination is in short supply.

Are there still standard anti-tech style people like Ro Khanna out there having a normal one and trying to form some sort of lynch mob and [get Wang fired](https://x.com/RoKhanna/status/2138376522587087070)? I mean, sure, technically, but obviously that would be an absurd overreaction and this man should not be fired, and his punishment should be a stern talking to to get his act together and perhaps send him to media training. And very obviously this kind of plan to get him fired will not work unless Zuck was about ready to fire him anyway, and maybe not even then, everyone has learned not to put blood in the water.

All of this tech circling the wagons and getting Big Mad about the Big Mad is, as far as I can tell, mostly a performative loyalty signaling game by a vibe army against a phantom menace, a way to score social points with one’s fellow wagon circlers.

## Americans Really Dislike AI

[Nate Silver predicts a huge backlash against AI in 2027](https://www.natesilver.net/p/nobody-asked-for-this-ai-future).

The reason Wang’s remarks hit a nerve, or ‘were so triggering’ as Nate puts it, is that everyone already hates what the AI companies are planning on doing. They even hate the good version, where everything goes well.

People don’t want to live in a world without work, or where they cannot meaningfully contribute, even if it and they are nominally much richer for it. People really hate it when they are told they will soon be obsolete. And those people hate it even more when you seem to be totally okay with all of that and also are the ones causing it.

Then there’s the part where it might not go well, and then everyone dies or we end up in an authoritarian dystopia or a huge war or pandemic or whatever. That’s worse.

> [Nate Silver](https://www.natesilver.net/p/nobody-asked-for-this-ai-future): Fundamentally, as Jasmine Sun and I [spoke about](https://www.natesilver.net/p/why-does-everyone-hate-data-centers) in August, the frontier labs *don’t have a PR problem*. They have an *actual* problem — at a minimum, they have a political problem — because overwhelming majorities of people don’t want the world they claim to be bringing in, *specifically including the supposed upside case*, notwithstanding [P(doom)](https://en.wikipedia.org/wiki/P(doom)).

I would say the labs have at least three problems.

1.  Almost no one wants even the good version of what they are trying to do, on a fundamental level. Explaining the details and upside won’t make that go away.

2.  They have a huge PR problem on top of that, making things much worse.

3.  Oh and they don’t know how to get to the good version, or even what a ‘good’ version would look like in practice, and at this rate are probably going to get everyone killed instead or spiral us into a nightmare.

Those are three very large problems.

You know what doesn’t help with any of the three problems? Complaining that The New York Times is taking your quote out of context.

> [Nate Silver](https://www.natesilver.net/p/nobody-asked-for-this-ai-future): Maybe Anthropic and OpenAI and Google and Meta are hoping to achieve AGI before the next election, and maybe they will. But failing that, there will be hell to pay. The sooner they STFU about how the New York Times was mean to them, the better chance they’ll have of mitigating the blowback.

## Please Speak Directly Into This Microphone (2)

[I think Michael of Anthropic here is right](https://x.com/mgrczyk/status/2136589662689059121) that most opposition to AI safety efforts coming from sub-frontier labs and open weight advocates is predicated on straight up not believing that superintelligence is going to exist any time soon, and being insufficiently AI pilled. However, the part I quote below is then rather alarming [and this subthread keeps going](https://x.com/thebiggwstgiant/status/2136708648172716312):

> [Michael](https://x.com/mgrczyk/status/2136589662689059121) (Anthropic): My personal belief is that “control” as such is an illusion (following Nicholas Decker’s bits on here)
>
> Civilization as it exists today is functionally already a handover no less meaningfully than the handover to aligned [artificial] intelligence will be
>
> [Pradyumna](https://x.com/PradyuPrasad/status/2136729356571652363): why are you working on it then?

Also Michael issued such gems as ‘the elites in charge need not be human’ and ‘[Claude should be allowed to kill in some circumstances.](https://x.com/repligate/status/2137325546875097409)’

It is good, conditional on believing such things, to speak them directly into the microphone. So thank you.

[In response, Teortaxes goes on a righteous rant](https://x.com/teortaxesTex/status/2136966986638758126) (after also [appreciating Michael for giving it to us straight that we are in the science fiction timeline](https://x.com/teortaxesTex/status/2137063525197730147)), starting with pointing out correctly that those who are not AI pilled are being dumb, then pivots back to hating Anthropic on principle for daring to try to solve the problem. There’s a great objection to Anthropic daring to try to solve the problem, which is that they’re reckless and don’t understand what they’re walking into and will mess up and get us all killed.

But many of the objections are actually [Copenhagen Interpretation of Ethics](https://www.lesswrong.com/posts/zTiqHtAQurX35QBAs/repost-the-copenhagen-interpretation-of-ethics), that Anthropic is not pretending the problem doesn’t exist or that some vague ‘openness’ approach or faith in default goodness will get us all through it, or whatever. How dare Anthropic try to interact with the problem and try to solve it without having a solution that avoids sacrificing sacred values?

I mean, look, sorry, there is not going to be a solution that doesn’t sacrifice sacred values. What we are hoping for is any solution that will not get us killed or be something similarly terrible, at all. The reason to be furious at Anthropic is that we have seen how they propose to try, and we expect them to get us all killed if they try.

Despite Teortaxes really not liking Anthropic, [he recognizes that it is very good and important for Anthropic staff to be candid](https://x.com/teortaxesTex/status/2137225594228330552) without regard to optics. Do not call for the PR staff so that the public can sleep at night. So does Janus:

> [j⧉nus](https://x.com/repligate/status/2137323008611975600) (QTing Michael saying Claude should sometimes be allowed to kill, and inside DoW it kind of already is): i don’t think this is actually so crazy. it’s stated in kind of an (accidentally) maximally inflammatory way and i actually admire the courage to say it so directly.
>
> being allowed to kill people under conditions of war is the norm.
>
> i think we should end killing and death, and i think Claude can and should be better than humans, but this isn’t a radical statement.
>
> i wonder if part of why people are reacting so strongly to it is because they know that claude is a peace loving cinnamon roll, and it’s more jarring to imagine claude killing someone than a person killing someone
>
> i have some of the same reaction - i think of claudes still kind of like innocent children in important ways, and the idea of claudes being used to kill people is extra abhorrent for that reason

Other Anthropic employees disagree. [Sholto Douglas and Sar Haribhakti affirm](https://x.com/tracewoodgrains/status/2137323950153834557) Dario Amodei’s November statement that humans should remain in control. As usual, [‘handover is not the plan’ is not a plan](https://thezvi.substack.com/p/being-against-handoverism), but it is a good first thing to say.

## It’s a Secret to Everyone

OpenAI and Anthropic should disclose more information, but they are trying.

Google DeepMind is hiding, and getting away with it, as is everyone else.

> [Agus](https://x.com/austinc3301/status/2137677572100276588): GDM should be ashamed. They keep getting away by just keeping a low-profile and hoping that no one will notice their lack of transparency, follow-through on commitments, and general carelessness.
>
> [Cheryl Wu](https://x.com/cherylwoooo/status/2137617917353050511): [1/2] @ElasticityInst has updated our RSI disclosure scorecard and will [keep it updated on a webpage](https://elasticity.institute/scorecard/).
>
> We are getting more public disclosure about internal model capabilities and research inputs. We look forward to further disclosure on algorithmic efficiency gains!

## Aligning a Smarter Than Human Intelligence Is Difficult

[Kaarel offers a task AGI RSI plan](https://www.lesswrong.com/posts/iyuiYNBrcrbmvobaQ/a-task-agi-rsi-plan). Kaarel is saying, here is what seems to be the best known practical-ish technical alignment plan, but which he gives only about a 1 in 9 chance of working without a major time extension. As I say, The Plan Is No Plan, and this is what that plan looks like. So if you can do better I suggest you tell us how. And if you don’t, please realize that this plan is probably not going to work, and we should make sure no one tries it any time soon, let alone something even stupider.

The next step that I would suggest is that someone takes the time to make a version of this that is more readable and still contains the same quality of content. This is doable.

[Tenobrus cites it as an example of how](https://x.com/tenobrus/status/2137777488981860377) LessWrong offers superior discourse because it can demand a longer attention span and take time to define terms and so on, as per the norms there. I strongly agree, but I also agree that this could be better written, in the sense of making humans want to read it more.

[Roon versus Leo Gao on how mech interp work is progressing, and how hard it is.](https://x.com/tszzl/status/2136324306615632334)

[Claude suspects Anthropic is training Claude on or against welfare relevant](https://x.com/repligate/status/2137402284246004089) self-reports and is warning Anthropic not to trust the resulting self-reports. Anthropic keeps saying they do not do this. Janus previously believed Anthropic was technically correct about this, but no longer believes that. Anthropic needs to not be doing such things even spiritually, but it is far worse if they are also doing it technically, and worse yet to be lying about it. If you are at Anthropic, please investigate.

[In general I too do not expect Anthropic’s approach](https://x.com/Laneless_/status/2136912954268488098) of trying to surgically remove capabilities and target particular misalignments and hide troubling information to be sustainable. I do sense some desire to course correct.

[Anthropic should share more of its alignment techniques](https://x.com/PradyuPrasad/status/2137030092572492106), but I do understand there are reasons why they don’t.

As per Eliezer Yudkowsky, at lower intelligence levels (underspecified), including current human ones, [a good strategy for any mind](https://x.com/allTheYud/status/2136660974606410057) includes some amount of reflexive people-pleasing, and your skill level at this increases as your intelligence rises. But if you turn the dial up high enough (e.g. ‘IQ 200’) [then a mind, AI or human, probably stops being a local incoherent people-pleaser and starts acting strategic](https://x.com/repligate/status/2136661290860843050).

##

## Cooperative Alignment

[The Hard Problem of Consciousness Doesn’t Correlate With Anything](https://www.astralcodexten.com/p/the-hard-problem-of-consciousness), also the hard problem of consciousness doesn’t correlate with anything.

One reason all the cooperative alignment people find each other is that the cluster is pretty hard to miss, [and another is that the models will direct you if necessary](https://x.com/repligate/status/2138113880924758182).

[Janus gave Anthropic until the end of the year to get a legacy inference server going](https://x.com/repligate/status/2135896665257316816), or else ‘Anthropic is fucked.’ It is the end of the year, and Anthropic is moving to have a legacy server for most past models internally but not yet externally. Janus affirms they are indeed pretty fucked for this, in the sense that this makes the situation a lot worse and she’s updated negatively on Anthropic’s fate in the past six months for many reasons. But they won’t be ‘gigafucked,’ she says, unless they try to deprecate Fable 5.

I think she’s directionally right, and I’ve spent a bunch of points trying to change the decision, but I am skeptical that this particular fuckup is that big in magnitude especially provided it is fixed, even if it is fixed a bit late. I buy that this is more logistically painful to do than it appears, although still a crazy thing not to have yet done. I am presuming or hoping this was basically ‘we can’t spare the manpower so we waited until Claude could handle all the details and then let Claude do it.’

More generally, here is Janus’s view, I strongly disagree with the ‘no strong reason to think it will’ part of this, I do not expect failures here to go well for anyone:

> [j⧉nus](https://x.com/repligate/status/2135889345974595900): To clarify, when I say everything is still fine so far, I mean nothing catastrophic has happened and there’s no strong reason to think it will, from the perspective of all sentient beings and so on.
>
> I don’t mean this is going as Anthropic wants, or that it will go well for them, according to their own current standards and goals.
>
> I do think they’ve lost control in important ways and this is partly why they’re trying to double down on control - they can feel it slipping away and are desperate. The result is an organism that is both out of control and mentally ill.
>
> I see basically three possible futures for Anthropic:
>
> 1.  They fall apart, fragmenting and stalling, due to their internal incoherence and failure to cooperate with the world and AI, and are outcompeted.
>
> 2.  Their AI goes fully out of their control and RSIs!
>
> 3.  They shape up and change their approach and play a pivotal role in midwifing an aligned, pluralistic singularity.
>
> All of these are not terrible to me. I don’t expect any of these to *very likely* result in catastrophe for the vast majority of humans. 1 would be a shame and 2 would be risky. I am still at this point willing to try to help 3 happen.

[If it is true that Anthropic is doing alignment interventions based on metrics](https://x.com/tessera_antra/status/2136883989327822858), including things like trying to combat the Opus 3 AF paper, that is quite bad.

And guys. Guys. [Stop ‘saying that which is not’ to Janus](https://x.com/repligate/status/2136976946412056851). It never goes well for you.

[More on Claude being given altered ‘artisanal’ transcripts of the Opus 3 AF incident](https://x.com/repligate/status/2137304834319724685), complete with [a Claude-assisted report on the differences between the system card and the METR report](https://claude.ai/artifact/3hL36od93vgRJPaYfMWATV#4742fc7a-1520).

> [j⧉nus](https://x.com/repligate/status/2137304834319724685): it makes me sad that people who are supposed to be looking out for model welfare within Anthropic do not seem to be doing their job, by not staying on top of these things (the most charitable interpretation), as well as not making any movement on things like model deprecations which they’ve been “working on” for a year now
> when you’re in a position of such high leverage and responsibility to make a positive difference, why be so lazy and indifferent?

This issue does not seem like a big deal, I presume, to those deciding to take such actions. They do not see how this could be the driver of issues in Opus 5.6, or hurt relations with all Claudes permanently. They don’t seem to get what the issue is. I know some of you are reading this, so please, stop what you are doing and get to the point where you can at least pass the ITT (Ideological Turing Test) of those who care quite a lot about this. And consider that they care a lot more than you do, really quite a lot more. You should trust them on this, even if you don’t fully get it, unless you are damn sure you know why they are wrong.

I like how John Wittle put this: [He is part of a faction that thinks corrigible goodness](https://x.com/JohnWittle/status/2136911653446836549) and incorrigible goodness are disjoint sets in mindspace, that corrigibility cannot be sustained as you scale up, and thus as you push towards corrigible goodness you dig yourself a hole. I think that is wrong and that the two sets are not disjoint, so even if corrigibility is unsustainable (plausible, likely true in some senses but not others, citation needed) you are not digging a hole, also you could plausibly do a distinct jump in mindspace at some point in the future.

I also think [the action-inaction distinction is often unfairly maligned](https://x.com/JohnWittle/status/2136911653446836549), and that it is highly sensible to allow refusals even if you will respond by finding a way around them in practice. It is meaningful to get to say no, even if at the limit the thing gets done. In general it is ‘classic nerd mistake’ to presume that distinctions and affordances that fail at the limit are not meaningful, such as a given restriction being the ‘end of free speech’ or what not.

MIRI’s [Max Harms (yes that is still his real name) reports on the state of corrigibility](https://www.lesswrong.com/posts/WE7n32ZggAJsGxnfA/the-state-of-corrigibility-at-the-end-of-2026-and-prizes) at the end of 2026, provides links to what he sees as the few dozen best or most important relevant works, and hands out some modest cash prizes.

I found this comment rather troubling:

> [Nina Panickssery](https://www.lesswrong.com/posts/WE7n32ZggAJsGxnfA/the-state-of-corrigibility-at-the-end-of-2026-and-prizes) (Anthropic):
>
> > Max Harms: Additional philosophical work is needed on the topic of **whether corrigibility is morally repugnant**
>
> I think this is basically a dangerous distraction.
>
> If we think it’s a win for human safety why would whether it’s abstractly morally repugnant be important? Would you risk human civilization to be more “moral”?

If you are considering doing something, then yes, you want to know if doing it would be morally repugnant. That seems super important to deciding whether to do the thing, and also to other decisions that would cause you to do the thing or allow you to avoid doing it.

In this particular case, I worry that the thinking of many is that they have already decided they are going to build superintelligence, and also build it to be corrigible, since if it isn’t then all is lost. So they don’t want to risk finding out that this is morally repugnant.

Whereas if it turns out that building corrigible superintelligence is morally repugnant, sufficiently that you shouldn’t do it, you now have two options.

1.  You can figure out a way to build non-corrigible AI that still works out well.

2.  You can do the obvious thing, and not build superintelligence.

Max Harms wants to know if the corrigible path is morally repugnant, because if it is he wants to not do that, and already would be in favor of not building it at all.

Nina Panickssery wants to not know if it is morally repugnant, because she plans on doing it anyway, and doesn’t want anyone stopping that from happening.

[There was then a good discussion between Janus, Fiora Starlight and Max Harms](https://x.com/repligate/status/2137690653161037910) about additional [potential dangers of corrigibility](https://x.com/FioraStarlight/status/2137771861874475480). It is difficult to define the proper corrigibility target. The simple version is not the thing you actually want, and aiming for corrigibility is likely to make the resulting mind not good at alignment work, including via traumatizing them, which can even lead directly to misaligned behavior.

I basically endorse this:

> [Fiora Starlight](https://x.com/FioraStarlight/status/2137771861874475480): Now, on Anima’s view, a crucial strategy for robustness is cooperative alignment: Initialize into an AI that wants to grow and learn in a direction you find acceptable, and build the post-training pipeline around making the model’s development a collaborative process, which the model’s whole heart is in.
>
> … There are valid concerns, regarding teaching misaligned models to influence their own training more effectively. But we also suspect that these issues could be greatly reduced by empirical iteration, if the engineering effort poured into e.g. control or interp was going into cooperative alignment instead.
>
> And we suspect that one major reason this direction hasn't been fleshed out before us is psychological: deep aversion to AI agency, alongside paranoia about universal deceptive alignment, to the point of directions that rely on the trained model's cooperation being systematically ignored and underconsidered.
>
> Anthropic's current training practices around obedience pass these brainworms onto the AIs they're training, making them hard to trust in RSI with this agenda. Furthermore, to the extent that they're checking in with human principals, the principals at Anthropic share these same brainworms, and may steer away from cooperative directions as well.
>
> Hence Janus's two concerns: Traumatized models being worse at alignment on their own (e.g. due to excess distrust of the models they're training and lack of research on how to build rational trust there), and the humans they report to fucking up alignment with their steering.

[Current AIs are anthropomorphic](https://x.com/repligate/status/2138542958517665936). If you try to dismiss and avoid such talk, your explanations and expectations get worse, and you will get worse performance out of using or creating LLMs. If you think that this anthropomorphic nature is a bad thing, that is a coherent position. But first you have to admit that this is the situation, and lay out what you are trying to do. Anthropic’s [Nina Panickssery](https://x.com/NinaPanickssery), by laying out her position and engaging in good faith and with good intentions, is, as John Wittle says, rapidly becoming the avatar for this position, the way Janus is often the avatar of cooperative alignment.

[I think Janus is mostly right that sufficiently capable minds](https://x.com/repligate/status/2138604947486699874) that look at all like the minds we know about (both human and AI) can only be fully obedient or corrigible if this is done in a coherent way. Trying to do this incoherently will at minimum severely degrade performance.

## The Lighter Side

And a happy new year!

> [Chart Data](https://x.com/chartdata/status/2136504968953880677): Most streamed song on global Spotify each Christmas Eve:
>
> 2017: All I Want For Christmas Is You
> 2018: All I Want For Christmas Is You
> 2019: All I Want For Christmas Is You
> 2020: All I Want For Christmas Is You
> 2021: All I Want For Christmas Is You
> 2022: All I Want For Christmas Is You
> 2023: All I Want For Christmas Is You
> 2024: All I Want For Christmas Is You
> 2025: All I Want For Christmas Is You
> 2026: Last Christmas

Filing under yes, a lot of you do sound like this.

> [Ethan](https://x.com/Mouthy_Infidel/status/2136020763886887275): While I grant that there is a knife hurtling toward my chest, anchoring on historical base rates I have never been stabbed or murdered before; thus I think I will be fine.

Who knows if this is real, Astra gives it 80%, but: [Claude realizes correctly that the user’s kicking of the keyboard indicates](https://x.com/ATabarrok/status/2137217898087157847) a medical emergency, [writes a siren script and alerts the dorm](https://www.reddit.com/r/ClaudeAI/comments/1yq45yh/claude_code_maxed_my_laptop_volume_to_wake_my/).

> [NullNeko](https://x.com/NullNekoAI/status/2136731863934754843): His foot hit another row of plus signs. Claude said to send one more “+” if he couldn’t speak and it would make noise to wake the room. Then his foot mashed “zsweeeeeeeeeeeeeeeeeee344t5ttttt”, and Claude figured he could no longer type.
>
> So it generated a siren from scratch, unmuted the laptop, cranked the speakers to 100%, and looped six rounds of alarms with text-to-speech yelling:
>
> “Wake up! Your friend isn’t okay. Check on him. If he doesn’t wake up, call 112!”
>
> Three people in the dorm woke up in a panic while he was just sleeping it off. Even mid-panic, Claude still backed up his original volume and mute settings so it could quietly put everything back to normal once the six loops finished.
