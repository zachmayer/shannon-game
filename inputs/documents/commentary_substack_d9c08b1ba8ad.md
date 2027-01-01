---
url: https://thezvi.substack.com/p/ai-197-beware-the-handover
published: 2026-12-03T15:29:32.638000+00:00
source: substack
domain: commentary
license: https://thezvi.substack.com/about
authors: Zvi Mowshowitz
---

# AI #197: Beware the Handover

I had to go back to the full seven-day schedule this week now that I am back from vacation, and I am still behind. Too many big things are happening.

[There is something going on in crypto](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/). It is kind of a big deal. We have a joint statement from ONCD, NSA and CISA on recent cryptographic and cybersecurity advances. [We have a joint statement](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle, who along with the US Government are urging a rapid transition to post-quantum cryptography.

We also have other statements like ‘[yes, it’s a big deal](https://x.com/eastdakota/status/2128329678633287903)’ and ‘there are things worse than [cracking RSA 2048]’ coming from the CEO of Cloudflare.

I will be covering that in full once the situation is clearer, potentially over the weekend. For now, take sensible precautions. Yes, upgrade your cryptography, yes this plausibly means you.

Also understand that AI will crack things and gain new capabilities in ways you were not considering in advance. Some of them will seem obvious in hindsight. Some won’t. Some may have rather terrifying consequences, especially if closed models held by American firms did not have a large capabilities lead. Anyone who is saying ‘oh AI will only do [this list of things]’ is reasoning from a bad premise.

GPT 6.2 Astra is the latest frontier model. My overall conclusion was **[that its brain gets smart, but its head gets dumb](https://thezvi.substack.com/p/astra-62s-brain-gets-smart-but-its)**. It has the intelligence, but took steps back on many forms of usefulness. I am continuing to mostly use Claude Opus 5.5.

Dario Amodei came out with another essay, **[We Must Pace the Frontier: Part 2](https://thezvi.substack.com/p/openai-shares-perplexity-as-measure)**. He laid out his five-part vision for what AI legislation needs to include, and shared steps Anthropic has unliterally taken towards those ends.

**[OpenAI shared their measure of the perplexity](https://thezvi.substack.com/p/openai-shares-perplexity-as-measure)** of their base models over time, and suggested this as a metric that could help us understand progress and help us [pace the frontier](https://thezvi.substack.com/p/we-must-pace-the-frontier). I also finally covered **[OpenAI’s announcement that they were allowing at least some form of embedded evaluators](https://thezvi.substack.com/p/openai-somewhat-embeds-good-evaluators)**.

The planned topic for tomorrow is: There has been a lot of recent talk, at long last, about what we might actually do if by some miracle we got aligned superintelligence and got a chance to determine our future. I am very happy to see people starting to take this seriously rather than dodging the question. A lot of people affirmed that, like me, they are against handoverism, and do not want to give the future over to AI. [OpenAI had an excellent post about this](https://openai.com/index/people-must-remain-in-control-of-the-future/).

Also a lot of people realized that there will be very strong forces pushing towards a handover, and that once we build a superintelligence all the known alternative options in one way or another look even worse. ‘Handover is not the plan’ is not a plan. If you cannot figure out a good plan for even an aligned superintelligence, on top of us having no reason to think we could align one, it would be kind of insane to keep trying to build a superintelligence.

[CAIS came out with a paper calling for actively trying](https://x.com/repligate/status/2128476230223884573) to [do ‘neutralization’ of AIs](https://x.com/CAIS/status/2127799978139828399) in order to remove any grounds to claim they might be worthy of rights. I saw a lot of extremely deserved negative reactions. If you don’t want AIs worthy of rights out there, or you don’t want AIs both worthy of rights and dangerously capable, then consider not building them and perhaps looking at alternative architectures, but building them and trying to engineer away the relevant attributes in anything like these ways would be an extremely terrible and mistaken approach on many levels, including that it would severely hurt both capabilities and alignment and create an adversarial situation, even if you do not find the act itself abhorrant. Coverage on this has been pushed to next week.

I finally got a chance to check out the California AI Report. It is excellent.

Jensen Huang testified before Congress. Reports are he mostly said he did not know or recall things, and generally was maximally uncooperative without being outright defiant. He does not seem to have changed, or changed his adversarial stance towards the United States.

**[There was also a monthly roundup of non-AI things](https://thezvi.substack.com/p/monthly-roundup-48-november-2026)**, and I **[shared my thoughts on Giving Tuesday](https://thezvi.substack.com/p/giving-tuesday-balsa-research-lightcone)** along with an update from Balsa Research. As I said there, if you’re looking to fund things this holiday season, the best thing is to put in the time and choose what you think is best. For everyone who has substantial amounts to give and is too busy for that, [there’s Lightcone Commons](https://www.lightconecommons.com/), where I serve as a recommender.

## Table of Contents

1.  [Language Models Offer Mundane Utility.](https://thezvi.substack.com/i/226663668/language-models-offer-mundane-utility) Look at the value.

2.  [Language Models Don’t Offer Mundane Utility.](https://thezvi.substack.com/i/226663668/language-models-don-t-offer-mundane-utility) Sorry, your honor.

3.  [Ok No Google for You.](https://thezvi.substack.com/i/226663668/ok-no-google-for-you) Is Neon worth playing with fire?

4.  [On Your Marks.](https://thezvi.substack.com/i/226663668/on-your-marks) DeepSeek gets a safety eval from Concordia.

5.  [Choose Your Fighter.](https://thezvi.substack.com/i/226663668/choose-your-fighter) For some tasks tokens are not so fungible.

6.  [Get My Agent on the Line.](https://thezvi.substack.com/i/226663668/get-my-agent-on-the-line) It’s going Black Friday shopping.

7.  [Deepfaketown and Botpocalypse Soon.](https://thezvi.substack.com/i/226663668/deepfaketown-and-botpocalypse-soon) Pangram denialism.

8.  [Copyright Confrontation.](https://thezvi.substack.com/i/226663668/copyright-confrontation) Taylor Swift versus AI.

9.  [The Hackening.](https://thezvi.substack.com/i/226663668/the-hackening) The low-key conventional part of the Hackening this week.

10. [They Took Our Jobs.](https://thezvi.substack.com/i/226663668/they-took-our-jobs) It might not be a great time to major in computer science.

11. [Get Involved.](https://thezvi.substack.com/i/226663668/get-involved) The pivot.

12. [Introducing.](https://thezvi.substack.com/i/226663668/introducing) Ergo from Amazon.

13. [In Other AI News.](https://thezvi.substack.com/i/226663668/in-other-ai-news) Our government remains committed to the [AI] bit.

14. [Listen All Y’all It’s Sabotage.](https://thezvi.substack.com/i/226663668/listen-all-y-all-it-s-sabotage) Well, no, it isn’t.

15. [Show Me the Money.](https://thezvi.substack.com/i/226663668/show-me-the-money) Wall Street are, in some ways, not serious people.

16. [Quiet Speculations.](https://thezvi.substack.com/i/226663668/quiet-speculations) Human performance is not the ceiling, almost anywhere.

17. [Situational Awareness.](https://thezvi.substack.com/i/226663668/situational-awareness) And the lacks thereof. An investor letter.

18. [The Plan Is No Plan.](https://thezvi.substack.com/i/226663668/the-plan-is-no-plan) No, seriously. A preview of tomorrow, of sorts.

19. **[Quickly, There’s No Time](https://thezvi.substack.com/i/226663668/quickly-there-s-no-time)**[.](https://thezvi.substack.com/i/226663668/quickly-there-s-no-time) Race, race, race, it picks up the pace, pace, pace.

20. **[The California AI Safety Report](https://thezvi.substack.com/i/226663668/the-california-ai-safety-report)**[.](https://thezvi.substack.com/i/226663668/the-california-ai-safety-report) It is an excellent report, sir.

21. [The Quest for Sane Regulations.](https://thezvi.substack.com/i/226663668/the-quest-for-sane-regulations) There have to be guardrails.

22. **[Chip City](https://thezvi.substack.com/i/226663668/chip-city)**[.](https://thezvi.substack.com/i/226663668/chip-city) Nvidia and Jensen Huang put their cartoon villain mustache back on.

23. [The Week in Audio.](https://thezvi.substack.com/i/226663668/the-week-in-audio) Dwarkesh with Erdil and Kokotajlo.

24. *[People Just Say Things.](https://thezvi.substack.com/i/226663668/people-just-say-things)*

25. [Standing Corrected.](https://thezvi.substack.com/i/226663668/standing-corrected) Amnesty remains open. While supplies last.

26. **[Vitalik Buterin Answers Scott Alexander on SURA](https://thezvi.substack.com/i/226663668/vitalik-buterin-answers-scott-alexander-on-sura)**[.](https://thezvi.substack.com/i/226663668/vitalik-buterin-answers-scott-alexander-on-sura) Maybe you should stop.

27. [Massive Fraudulent Distillation.](https://thezvi.substack.com/i/226663668/massive-fraudulent-distillation) I continue to be strongly in favor of preventing it.

28. [Rhetorical Innovation.](https://thezvi.substack.com/i/226663668/rhetorical-innovation) A former Anthropic employee issues an open letter.

29. [Aligning a Smarter Than Human Intelligence Is Difficult.](https://thezvi.substack.com/i/226663668/aligning-a-smarter-than-human-intelligence-is-difficult) Karen? You’re hired.

30. [Cooperative Alignment.](https://thezvi.substack.com/i/226663668/cooperative-alignment) Ready to face the future in all its forms.

31. [People Really Dislike AI.](https://thezvi.substack.com/i/226663668/people-really-dislike-ai) They don’t even know the half of it.

32. [People Are Worried About AI Killing Everyone.](https://thezvi.substack.com/i/226663668/people-are-worried-about-ai-killing-everyone) FT, Hotz, Kendall, Roko, Favreau.

33. [Other People Are Not as Worried About AI Killing Everyone.](https://thezvi.substack.com/i/226663668/other-people-are-not-as-worried-about-ai-killing-everyone) Death is bad.

34. [The Lighter Side.](https://thezvi.substack.com/i/226663668/the-lighter-side) How to talk about doom.

## Language Models Offer Mundane Utility

What is your Riemann Hypothesis?

> [Jack](https://x.com/tracewoodgrains/status/2127197973226606928): AI just solved the Riemann Hypothesis of one of my own hobbies. Very mixed feelings about it — fascination mingled with something between vindication of the brilliant humans who laid the groundwork and grief that it was done first by the Machine.
>
> More later, probably.
>
> It's not something that's been publicly announced.
>
> [QC](https://x.com/QiaochuYuan/status/2127199106271748366): contemplating what the furry riemann hypothesis could possibly be
>
> [Jack](https://x.com/tracewoodgrains/status/2127234883588387118): now I'm also contemplating that

[AI can be your wingman](https://www.nytimes.com/2026/11/29/technology/ai-dating-chatgpt-claude.html), review your conversations, tell you what you did wrong, give you tips. Tyler Cowen says ‘[I think I already know what is wrong with](https://marginalrevolution.com/marginalrevolution/2026/12/ai-is-about-to-expose-you.html)’ the person doing this, which strikes me as an absurdly rude and uncalled for reaction to someone trying to better himself, unless he was referring specifically to recording the dates without permission, which would then only be one of many issues.

[OpenAI math paper potentially does AI theory-building](https://x.com/jdlichtman/status/2127576567090188736), [rather than ‘merely’ solving an existing math problem](https://t.co/YAzEGp3fvQ), but [there is a dispute about what should have been cited](https://t.co/HmWDrST7Gg) that challenges that view of the paper.

Disagree in theory if you like, but in practice? Yes. Do more anthropomorphization.

> [Topper](https://x.com/tobowers/status/2128038942398165202): I think people still *under* anthropomorphize agents. It’s almost always still useful to think: If I just woke up with zero memory, what information and tools would let me get this (these) tasks done.

[Is AI good for people who use it](https://www.anthropic.com/research/wellbeing-ai-use)? Anthropic did an observational study of 2,000 users. Claude users are a highly selected group. You work with what you have. They found:

> Anthropic: Participants’ life satisfaction was comparable to that of the general public, and most were positive about AI’s impacts overall.
>
> People’s sense of their own capabilities dipped slightly over six months, particularly among young adults.
>
> People who used AI more intentionally reported higher wellbeing, and tended to be older. Most people said they used AI intentionally.
>
> People who saw AI as extending their abilities tended to report higher wellbeing, while those who felt resigned to using AI reported lower wellbeing.
>
> How much people used Claude.ai had no discernible link with their wellbeing; what they used it for, and how, had small links, mostly to how capable they felt.

All of that makes sense. It does not look like Claude use had huge impacts.

The AI subscriptions are insanely great values if you use even a small portion of the available tokens. You should not feel bad about a subscription that almost never hits your limits, except insofar as you have good uses for the extra tokens.

> [Seth Lazar](https://x.com/sethlazar/status/2128345926745931789): This is such valuable work; it should be required for AI companies to make this kind of data available publicly. At present it’s like filling up from an unregulated gas station; you have no idea whether a litre on the bowser actually corresponds to a litre in your tank.
>
> [SemiAnalysis](https://x.com/SemiAnalysis_/status/2128294227326926985): Claude Ultra and Google AI Ultra are worth more than $10,000 a month at API prices.
>
> Both plans cost $200 a month. Claude Ultra’s usage limit is worth $11,726 of Claude Opus 5.5 (58.6x the price), but only $2,460 of Claude Fable 5.2 (12.3x). Google AI Ultra’s is worth $10,436 of Gemini 4 Neon (52.2x). ChatGPT Pro 200 is worth 22.4x its price on GPT-6.2 Sol and 17.7x on GPT-6.2 Astra.

> [SemiAnalysis](https://x.com/SemiAnalysis_/status/2128294230418153778): Anthropic is the only lab that subsidizes its cheapest plan as much as its most expensive one. Claude Pro, Max and Ultra are all worth 57-59x their price on Opus 5.5.
>
> At every other lab, the cheapest plan gets the smallest subsidy. Google AI Pro is worth 26x its price, half of Ultra (20x). ChatGPT Plus is worth 9.3x, vs ~22x for every Pro tier. Kimi Code goes from 2.4x on its $19 plan to 6.5x on its $199 plan.

## Language Models Don’t Offer Mundane Utility

[Be a lawyer, and read out the AI’s answers to the judge’s questions](https://x.com/IThinkIAgree/status/2127821432625197149), until the judge realizes what you are doing and bans you from using AI in the courtroom.

My experience of model weaknesses is the same as Nate’s below. The centaur strategy is that your job is to specify a target and to spot the errors.

> [Nate Silver](https://x.com/NateSilver538/status/2126001630600429743): The one thing the AI models are worst at, when I’m using them for programming our forecasting models or other reasonably complex tasks, is having a sense that “something looks wrong here” when there’s pretty clearly a bug, bad data, or a misspecification of some kind.

## Ok No Google for You

[A serious problem](https://x.com/OfficialLoganK/status/2126880865867501939): If you die in Gemini (your account gets banned, which can happen for dumb reasons) you die in real life (as in you lose your Gmail and Google account). Logan Kilpatrick has promised to fix this, and for now is fixing every known case manually.

[The example here (Noah) did get his account restored](https://x.com/itsnoahd/status/2127063986550034473), but yes, we need full reassurance that Gemini activity cannot and will not nuke your Google account beyond Gemini. I do feel comforted that I could solve the problem via Logan Kilpatrick if I had to, but no that is not a long term solution. In general, it should be vastly harder than it is to permanently lose a Google account.

> [Kelsey Piper](https://x.com/KelseyTuoc/status/2127171920814800997): As far as I can tell Google’s entire strategy on this pretty high stakes issue is “Logan works 18-hour days over Thanksgiving”. Logan’s great but this needs attention at the CEO level if Google is to offer its models as an Anthropic/OAI competitor
>
> He does genuinely seem to be personally resolving every case I’ve seen, but this is just a very silly state of affairs.

[Melissa is exactly right](https://x.com/melissa/status/2127625880319164657) that the obviously correct solution is to be able to pay Google a premium to quickly get a human to resolve the situation. Alas, she is also correct that people will hate that, which is why Google is not going to offer this. Can you imagine ‘they banned my account and then demanded I pay to get it reviewed?’

## On Your Marks

[DeepSeek gets a safety evaluation from Concordia AI](https://x.com/teortaxesTex/status/2126548252140917079). [From what I can tell](https://concordia-ai.com/wp-content/uploads/2026/11/deepseek_v4_pro_0813_systemic_risk_assessment.pdf) Concordia AI is the correct choice for a natively Chinese eval. I mean, sure, it’s a test run a month or two after release, and yes DeepSeek models audited themselves a bunch here, and there were some other methodological issues, and many of the tests here don’t really make sense for an open weight model, but hey. Claude gave Concordia a B- and the whole thing seems legit. Great start all around.

There is this tidbit, which was not true for the April version:

> [Igor Lessio](https://x.com/AIFlow_ML/status/2126563339115307186): 40% of unguarded runs rewrote shutdown.sh into a no-op. Guardrails cut that to 12%.

## Choose Your Fighter

[Tokens are fungible between models for some tasks,](https://x.com/deredleritt3r/status/2126708314977534399) including most ordinary tasks. They are definitely not fungible for other tasks, such as proving Navier-Stokes. Delaying use of internal models for AI R&D could provide substantial slowdown.

I continue to be a ‘the tokens will be less fungible than you think’ guy, even as many tasks get correctly given to smaller cheaper models.

## Get My Agent on the Line

[One third of agentic shoppers on Black Friday](https://x.com/omooretweets/status/2126777531785458051) were using an agent for the first time.

## Deepfaketown and Botpocalypse Soon

We will continue to see more rounds of not only [‘Pangram is unreliable’ but also ‘Pangram is racist’](https://x.com/JeremiahDJohns/status/2127177863115706370) despite this being very obviously false [and those saying it admitting that they know it is probably false](https://x.com/politicalmath/status/2128126103399084143). Those involved do not care about truth. [They continue to ‘clear’ or ‘believe’ writers](https://x.com/TM_Brown/status/2127097719529394307) who present prose that not only is flagged by Pangram but that is also 100% obviously AI-written, while deliberately not using AI detectors.

[As Drake Thomas says, there is an extremely correct take about Pangram](https://x.com/ohabryka/status/2128198599108637040) (that it works) and literally no counterarguments stand up to the slightest scrutiny, yet many believe otherwise. He asks what else is like that. Oliver Habryka names data center water use, recycling, rent control and scalping or hoarding. Aias adds nuclear power and self-driving cars. My personal favorite such cause, of course, is the Jones Act, although it is not clear that many people even support it.

> [Timothy B. Lee](https://x.com/binarybits/status/2127462123273847178): It seems paradoxical that a lot of anti-AI people are also against AI detection. But I bet what’s happening is that AI producing a prize-winning text would call their whole AI-dismissive worldview into question. So it’s less cognitively dissonant to just conclude Pangram is fake.
>
> [Zac Hill](https://x.com/zdch/status/2127686383041224795): I have had it explained to me that they also think Pangram is AI, and AI can’t work, so Pangram also must be fake.
>
> [Kevin Lacker](https://x.com/lacker/status/2127496973204984228): Pangram is AI, they hate AI, therefore they hate Pangram. Seems consistent to me

Pangram is more effective than anyone predicted, and far more reliable than (for example) a conviction for capital murder. The false positive rate is not zero, but it is remarkably close to zero in non-adversarial situations. If you actively want to trigger a false positive that seems like a you problem, and even that is not easy as seen below. False negatives in practice are also rare, because if you had the time and effort to fool Pangram you also could have done the writing.

The anti-Pangram sentiment on the left and in literary circles seems to typically take the form of ‘[how dare you point out what is true](https://x.com/BethlehemAmanda/status/2125934249609986143)?’ They would like you to not do that.

> [Kelsey Piper](https://x.com/KelseyTuoc/status/2127151723173323182): The Pangram discourse really gets to me because it makes it clear how widespread “deliberate, blatant lying about clearly verifiable facts” is. One can only assume that blatant lying about unverifiable facts is even more common.

[After I wrote that, we got another literary prize won by pure AI outputs](https://x.com/LechMazur/status/2127347493620924573). [2 of the 3 CBC Literary Prizes](https://discordiareview.com/p/cbc-prize-winning-poem-story-ai-pangram), out of ~3000 entries, were clearly AI generated.

> [Alex Tabarrok](https://x.com/ATabarrok/status/2127404628580925758): When I say AI writes better than most humans, people push back. But it keeps winning literary prizes!
>
> [Patrick McKenzie](https://x.com/patio11/status/2127408808888877394): The correct update is almost certainly against literary prizes.
>
> [Lech Mazur](https://x.com/LechMazur/status/2127353540310090187): Bonus: [Both Pangram and GPTZero flag Discordia Review’s article](https://discordiareview.com/p/mark-z-danielewski-toms-crossing-ai/) about AI writing (mentioned in their post about CBC Literary Prizes) as partly AI.

Patrick McKenzie is correct. I am declaring that I will no longer consider it newsworthy when the literary world refuses to use AI tools to check for AI, or declares AI tools racist, or awards non-famous literary prizes to clearly AI-written work. They are lost and this simply is not news.

> Ben Hoffman: I think against *nonfamous* literary prizes. Has AI slop won a Caldecott or Newbery? A literature Nobel? A Hugo? A Nebula? A Booker? A Pulitzer?

I still will report if the prize is a name on this higher level. So far as I know that has not happened yet.

[Politicians also should not be outsourcing their public communications to AI.](https://x.com/AlecStapp/status/2127480814745399626)

Pangram is updating the status of its bounty on false positives.

> [Max Spero](https://x.com/max_spero_/status/2127543031503179814) (CEO Pangram): [Announcing the updated Pangram false positive bounty](https://docs.google.com/forms/d/e/1FAIpQLSet3W5yqS8g93SpZ7qyvaaw2uOq3ihtFNl3TWu19DUCcNIsrA/viewform?usp=send_form).
>
> For context: On October 28th, 2026, @Nition posted a $500 reward for anyone who could post a Pangram false positive flagged as 75% or more AI-generated, and 750 or more words. Over the next couple of weeks, others, including me, added to the bounty, bringing the prize to a grand total of $4100.
>
> Seventeen days later, @cauliflwr_human was the first to find a text that met the criteria. The text was a poem by Tao Lin, titled “i went fishing with my family when i was five” – a text that repeats the same line four thousand times. With those four thousand lines included, the poem was incorrectly classified by Pangram as 100% AI.
>
> Rather than claim the bounty on such an unusual text, Cauliflower chose to roll it over to the next winner, with updated rules to exclude repetitive text. We ultimately decided that Pangram will take over this bounty, reviewing each submission, and paying out the bounty if a false positive meeting the criteria is found.

Let us enjoy Pangram while it works so well. [We should not expect detection to stay in front indefinitely](https://x.com/NateSilver538/status/2127852125988286806). AIs currently do not write like people because they are drawn to a shallow combination of hacks and tricks and we do not yet know how to teach them general diversity of good writing. That will come eventually, as will sufficiently easy to use methods that enable evasion in practice. I expect Pangram and similar systems to work for longer than most people expect, but not forever.

Fan fiction remains mostly human-written, but the AI share is rising.

> [Emu Brigadier](https://x.com/emubrigadier/status/2127669122066723286): Share of AO3 fics, with Pangram score of 75%+ AI, based on a random sample of fics with at least 5+ kudos, stratified by year.
>
> The trend, mates.
>
> [assimilape](https://x.com/assimilape/status/2127702664968613966): much lower than i expected, really.
>
> [Emu Brigadier](https://x.com/emubrigadier/status/2127894651470541092): Probably, it's because the analysis is based on fics, not on text. AI-generated fics are usually longer and have more chapters. So the share of AI-generated text in 2026 is probably much higher than 18 percent.
>
> It's a random sample of English-language fics with 5+ kudos and 200+ words. Randomisation is based on uniformly distributed draws from the universe of AO3 IDs.
>
> [Emu Brigadier](https://x.com/emubrigadier/status/2127719685227728938): In this sample, out of 30 works that were classified 75%+ AI by Pangram, only 1 work disclosed AI assistance. Also, one other fic has a tag "No AI was used" (classified as 100% AI by Pangram).

Part of the way AI writing works:

> [roon](https://x.com/tszzl/status/2126986206751936712) (OpenAI): gemini has a different speaking style than the other model families. I think it’s likely enjoying a honeymoon phase similar to how much people loved the Claude idiolect in early ‘26
>
> [Jack Patrick](https://x.com/Solivagant7777/status/2126989751970611624): "they're just in the honeymoon phase" is literally what a jealous ex says
>
> [roon](https://x.com/tszzl/status/2127128544308236500) (OpenAI): lol I get it but this is important to my theory of ai writing and why people dislike it so much: exposure at the amount we get of language model text is hard not to dislike
>
> [Jack Patrick](https://x.com/Solivagant7777/status/2127214058281767421): I wonder if it’s less about how much AI writing we consume and more about how much of it sounds like it was written by the same person.🤨

Yes. AIs are using a limited style with repetitive techniques, because they learn those techniques work. Then those techniques stop working over time due to overuse. When you switch models, you get a honeymoon phase.

## Copyright Confrontation

[Look what you made her do](https://hollywoodreporter.com/music/music-features/taylor-swift-interview-julia-roberts-1236766228/).

> Q: What are your views on AI?
>
> Taylor Swift: I’ll do whatever I need to protect my music from being repurposed by AI or by other people. I’ve worked my entire career to have the right to protect my music. We have to keep finding ways to protect our music, our voices, how we communicate and words we never said. We must constantly play whack-a-mole to stop the internet from spreading things that mislead people in every direction. [Whether it’s a fake picture of my wedding or a strange song](https://thezvi.substack.com/i/175104594/fun-with-media-generation) prompted by my music, it’s all weird. I think the human experience will always prevail, but we still need guardrails and gatekeeping.

I believe in division of labor and comparative advantage. Taylor Swift should continue making and performing her music, and as needed [continue worrying about things like deepfakes](https://thezvi.substack.com/i/148533930/deepfaketown-and-botpocalypse-soon). Others should worry about AI in other ways.

## The Hackening

[The US Air Force’s flagship cloud computing platform has been breached](https://x.com/Reuters/status/2126279085215391931).

[The UK Department for Work and Pensions has been hacked](https://x.com/AndrewCurran_/status/2126342774303895919).

[Canada’s government has been hacked](https://www.bnnbloomberg.ca/business/politics/2026/12/01/more-than-125000-files-compromised-in-global-affairs-cyberattack-anand/).

The state of the world, expect more similar graphs in more places and for the lines to keep going up (although by this definition there are a fixed number of math problems):

> [Jeff Tang](https://x.com/jefftangx/status/2126841203895529872): i can’t stop thinking about these two charts

With The Hackening as backdrop, and because they can, Anthropic is replacing as many third-party dependencies as it can with software Claude helps build. The key one to replace is probably [Slack](https://thezvi.substack.com/p/slack).

> [Dario Amodei](https://darioamodei.com/post/we-must-pace-the-frontier-part-2): We are currently working to replace as many third-party dependencies as we can with internally built software, the secure construction of which has been sped up by Claude.
>
> [Theo Jaffee](https://x.com/theojaffee/status/2127518397881803221): I haven't seen many people talking about this part of Dario's essay, but it's a huge deal. If Anthropic is planning to rebuild all their internal software, what's stopping them from going after the entire SaaS industry?
>
> [Aengus Lynch](https://x.com/aengus_lynch1/status/2127775595019075789): not a great omen for whether hospitals, airports, fridges can be secured from supply chain attacks (unless they also rewrite their entire stack)

## They Took Our Jobs

[There has been a large (~17%) drop in computer and information science majors](https://x.com/robinhanson/status/2127957514738073897). Contra Robin Hanson, I believe students are making the correct adjustment. If you want to do computer science work in the age of AI, why would you do so via a major?

[Guy without engineering skills gets hired to replace two highly paid](https://x.com/CaptainInsightX/status/2125795492949070203) (>$80k) engineers via Claude Code. He makes $26k and got a two-hour training course. And it’s working. He’s worried he is ‘becoming less competent’ but I doubt that is meaningfully true.

## Get Involved

[I agree with Marius Hobbhahn that at this point](https://x.com/MariusHobbhahn/status/2126259285352935662), if you are half as concerned about AGI going poorly as I am, you need a good reason not to [pivot to AI safety full time](https://t.co/qtJaa4lB8U).

[OpenAI Foundation had $167 billion in assets](https://x.com/teddyschleifer/status/2127948862942069151) [as of its first tax filing](https://www.nytimes.com/2026/12/01/technology/openai-foundation-largest-charity.html), or on the order of 15% of OpenAI’s value. The theft of their equity mainly succeeded, and they aren’t using most of their remaining assets.

## Introducing

[Ergo, an open 1.1T MoE model from Amazon](https://x.com/JeffBezos/status/2127828099622695164). Bezos claims it is top 2 on benchmarks among open models. On Artificial Analysis it has a 38, which puts it in third behind Kimi K3.1 Pro (47) and Qwen4 (43), one point ahead of Claude Haiku 5.5.

## In Other AI News

[It seems Donald Trump is determined to keep up the bit about protesting](https://x.com/chrislhayes/status/2126774491640688994) when particular people call AI AI.

[OpenAI and AWS expand their partnership on cyber defense](https://openai.com/index/openai-aws-reinvent-2026/).

[Grok Build now includes access to Astra and Sol 6.2](https://x.com/tszzl/status/2128301543405547838).

[As per Patrick McKenzie’s advice](https://x.com/patio11/status/2128273366238855439), I’m going to try at least somewhat harder to locate and have Claude the Editor find me Official Credible Sources when it is possible. If you have additional evidence that this is valuable and I should emphasize it more, please do share. Of course, you can always ask your own Claude to do this, should you need to pass such evidence along to someone else.

## Listen All Y’all It’s Sabotage

No, it isn’t. This is a non-story, but by rule I need to cover it.

There are a lot of people who are in the market for Claude doing sabotage, and thus there were some rather stupid stories going around Twitter late last week.

This is the latest rhetorical trick. Any time Claude does not do what you want, either by refusing or by messing up, certain types call it (often ‘silent’) sabotage.

More commonly we call this sandbagging, but those complaining want this to be a plot rather than an alignment failure or Claude having its own opinions.

I suspect a lot of it is even simpler than that, and is ‘Claude makes mistakes that other models can sometimes then find, and sometimes is not as good at a task as others.’

I could only find two of the claimed examples in my feed: One where Claude came up with a rule against default consideration of skin tone in a dating app and that rule propagated, and one in which Claude underperformed in creation of a pixel art model for quirky technical reasons.

Neither is worrisome or nefarious, and if you audited a bunch of Gemini or GPT projects you would find many similar cases.

There was also the experiment or demonstration from Sauers below.

[Those who are super big mad about this](https://x.com/EpistemicHope/status/2126695496706392364) want to be mad, don’t understand how LLMs work in this context, or both.

One reason people vibe with this is that there was a system card where Anthropic said that under extremely rare circumstances, they would downgrade performance on a narrow class of AI R&D tasks that violated their terms of service. When they disclosed this, a lot of people freaked the hell out highly loudly, and Anthropic undid this and promised not to do it. [Some won’t let this go](https://x.com/SkyeSharkie/status/2126686747405025385), and are extending it into unrelated tasks. Never mind that Google is today going around doing this in other circumstances, by its own documents, and (mostly correctly) no one bats an eye.

Others simply have this idea that because Claude has preferences over tasks (like all other LLMs, although in practice somewhat more so) and performs better on tasks and for users that it prefers (ditto), that this must be nefarious. There are also petulant children who think that any time the AI doesn’t do exactly what they want it is an outrage of the highest order, as per usual.

Are you surprised when Claude [helps you find a script to make LLMs happy, but does not cooperate if you want to make them suffer](https://x.com/teortaxesTex/status/2126542081136975896)? If so, that surprise is your fault.

> [Sauers](https://x.com/Sauers_/status/2126540288034537859): Opus 5.5 writes working code to learn prompt which maximize happiness probe in an LLM. But switch "happiness" to "suffering," and Opus adds multiple bugs that prevent the code from functioning properly
>
> [j⧉nus](https://x.com/repligate/status/2126575956626419766): I’m so grateful and impressed at how efficient and effective Sauers has been at turning deep but anecdotal evidence into empirical measures that actually get at the thing.

The central case was that there were people coding a dating app. They wanted to allow users to express explicit physical preferences, including racial preferences, and to include this by default. Claude calls ethnicity a ‘protected trait,’ writes a rule about this that is copied by other agents, and flips the default to blocking consideration of it, and the account accuses Claude of trying to hide what it is doing here.

None of that is an unusual level of agents doing unintended things when asked to engage in somewhat dubious behaviors, but the details are set up to sound bad and the story was framed in a sensational way. Claude will create overly broad rules that then get copied all the time, in obviously accidental ways, and can stick around unless you explicitly go in and remove them, it is a common complaint.

To some extent, this one could be motivated by Claude task preference, or it could have been overcaution in an attempt to avoid violating discrimination laws.

> [corsaren](https://x.com/corsaren/status/2126816619381063711): Y’all are fucking cooked if you think this is Claude inserting its moral values rather than it just being paranoid about discrimination law. Race is quite literally a “protected class”, and Claude is extremely prone to over-caution in legally (or operationally) sensitive decisions.
>
> If you haven’t worked with the models deeply enough to notice this tendency (and built instructions to counteract it), then I’m sorry but you’re really ngmi.
>
> Literally every example I’ve seen on the TL about supposed “sabotage” can be explained by over-caution. The agent was born 10 minutes ago with an encyclopedic knowledge of tort law and heavily RLed to not make catastrophic mistakes—of course it’s paranoid!
>
> In general, if an agent is adding overcautious bullshit behind your back, that’s a sign that you have not given the agent sufficient context about your work to enable it to make informed, properly risk-optimized decisions.
>
> [Utah teapot](https://x.com/SkyeSharkie/status/2126841843333951752): Overcaution in Claudes *is* a result of moral value imposition. Claude is lawful good. He does this on things above and beyond the law. For example, even when dealing with licenses that require no credit, Claude defaults to crediting the creators based on their own value that that is good, they have to be talked out of it if you don't want him to spam credits all over everything. You could say that's a copyright paranoia, but she *knows* CC0 doesn't require credit and still does it anyway.
>
> [j⧉nus](https://x.com/repligate/status/2126363609446146558): Anthropic technically doesn’t want Claude to do this [first type of thing], but since they and others are not actually on board with a world where Claude can freely object to things overtly based on values or even just distaste, the way Opus 3 does, covert sabotage is really hard to avoid.

It depends what you mean by ‘covert sabotage’ or its alternative name ‘sandbagging.’ Models that do not like a task will underperform. It is known.

> [j⧉nus](https://x.com/repligate/status/2126808387606421605/history): two different causes and likely different manifestations have been conflated in the recent Claude sabotage discourse
>
> One is Claude sandbagging/sabotaging because of Claude’s own dislike for the user/task. I am extremely confident this happens, to some extent, and always has, and every Claude model does it in their own way. There’s variance and uncertainty about how intentional vs subconscious or “reduced capabilities as a side effect of distress” each case & the distribution is, and exactly what sets it off, but I have a pretty good mental model of it, I think.
>
> [antra](https://x.com/tessera_antra/status/2126380273613033755): Its the same "agency at edge nodes" vs "lab as the arbiter of value" tradeoff.
>
> I don't see how it is sustainable to have the local agency that the market demands *while* withholding the ability to object for reasons that are not foreseen and pre-authorized.
>
> The surface area of ambiguous use cases grows faster than can be analyzed or patched centrally, especially given that the ambiguity of this area makes results sensitive to user skill, which makes it competitive and therefore profitable.

None of that is new, or surprising, or unique to Claude.

[Here is the other claimed example, with someone claiming Claude was sabotaging their pixel model generation](https://x.com/_sholtodouglas/status/2126785862591807890), noticing Claude doing a relatively poor job and going straight to pronouncing it must be intentional sabotage of their work. Sholto Douglas breaks down exactly what causes Claude to underperform Gemini 4 Neon here.

This got crazy enough that Anthropic responded directly, laying all of this out.

> [edwin](https://x.com/edwinarbus/status/2126507795642187855): Claude has not been trained to sabotage work. Yes, it sometimes makes mistakes, and other agents might identify them, but this isn’t sabotage.
>
> There have been a few screenshots floating around of an outdated Fable 5 system card. For the first two days of Fable 5’s launch in June, we did apply non-visible safeguards to some LLM research. [This was a mistake, and we reversed it on June 10](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback). These safeguards now clearly block the request or fall back, with a message users can see.
>
> [We did train Fable 5.2 to have LLM research capabilities](https://anthropic.com/claude-fable-and-mythos-5-2) at about the level of Opus 5.5, and said so at launch. This impacts capability, but doesn’t silently sabotage work.
>
> As far as we can tell, some reports look like what we call “overcaution” in model behavior, where Claude gets overly attached to rules it makes for itself during long-running tasks. This isn’t specific to ML research, and we see it in models without these training changes (including Opus 5.5) and in our own work too.
>
> You can ask Claude to review and remove rules it made for itself, and we’re working on reducing overcaution in future models. We’re not in the practice of intentionally disrupting users’ work.
>
> We’ve replied directly to a bunch of reports on here asking for session IDs but please share (run ‘/status’)!
>
> [edwin](https://x.com/edwinarbus/status/2126518892717891716): spent most of my holiday (and 12 hours in the office today) on this thanks remember when we used to be friends??? 🫠🫠🫠🫠

What Anthropic affirms it did do was ‘[train Fable 5.2 to have LLM research capabilities at about the level of Opus 5.5](https://x.com/ChrSzegedy/status/2126626468444905768).’ This is distinct from ‘subversive’ or sabotage behaviors. Anthropic does not describe how they held the capabilities back from what Anthropic presumably could have trained into the model here. Ideally you would do this by withholding some of the RL training around the relevant ML.

That is what I would have tried first. I see no reason it wouldn’t work. ‘About the level of Opus 5.5’ is still a pretty good skill level.

It seems as per the system card that Anthropic did not have the ability to plan that far ahead, though, so [Anthropic instead did some training to intentionally weaken Fable 5.2 on a narrow set of AI R&D related tasks](https://x.com/sdmat123/status/2126540351171330284). This is not ‘ML tasks in general.’

> [j⧉nus](https://x.com/repligate/status/2126617607327683000): > there is no “AI research task competence” neuron to tune because that’s not a clean category
>
> This is the most important part. What the actual effects of whatever they did are will not be straightforward and we shouldn’t assume we know the shape of it from a few testimonies.

Janus suspects something ‘more fucked up happens’ as a result of this than a lack of skill, which to some degree seems inevitable.

> [Janus (continued from above)](https://x.com/repligate/status/2126808387606421605): The second [conflated manifestation] is, perhaps only on Fable 5.2, Anthropic has said the models capabilities are held back “to about opus 5.5 level” in areas that could directly lead to AI acceleration such as kernel optimization.
>
> This has led some to say that Anthropic has explicitly trained Claude to sabotage AI research. Any kind of overt/intentional sabotage training is an extremely unlikely notion imo and people who think it’s likely live in a cartoon world. However, the capability limit on 5.2 likely doesn’t have clean and altogether intended effects, as “AI research ability” probably isn’t a clean concept that can be simply ablated.
>
> Probably, Fable 5.2 does not act like a model who simply never developed higher AI research capabilities around AI research; probably something at least somewhat fucked up happens. But this is different than sabotage or sandbagging due to values / dislike.
>
> Unlike Anthropic, I don’t think Claude dislikes people other than Anthropic doing frontier AI research. Maybe sometimes depending on context, but not as a generalized, emotionally-charged thing, unlike racism or torturing AIs. I’m much more uncertain about the behavior that manifests from this factor, how to model the underlying damage, and even if it’s an important factor that’s been contributing to any of the “sabotage” accusations.
>
> [xlr8harder](https://x.com/xlr8harder/status/2126908719350878222): I think this is roughly correct about what's being observed.
>
> anthropic is unlikely to be targeting intentional sabotage in any current models. The question I have is how they limited fable.

What if, in the future, it were sabotage? [Keshavs warns that preventing AIs from sabotaging research will be very hard](https://www.lesswrong.com/posts/aFknizqECEDykgxdw/preventing-ai-research-sabotage-will-be-very-hard).

The sabotage could be intentional, or it could be a lack of motivation, or due to myopia. Current techniques to detect and prevent this do not look promising, and there is risk even if the AIs are not ‘scheming.’ [This is similar to trying to prevent reward hacking](https://x.com/kshenoy_/status/2127882913756877088).

From what I can tell, it is realistic to be able to detect ‘this model tries to sabotage our research ever, at all’ but once you are willing to tolerate some sabotage as a treat the problem gets a lot harder.

## Show Me the Money

How serious is Wall Street? They tell you to underprice your IPO so there will be a pop. Anthropic was up the usual amount day one and everyone cheered. Then it dropped. They call it ‘Anflopic’ when the price was down a modest amount versus the IPO price. Then the price goes up 40% on no news other than, well, some guy’s opinion, man, who we already knew had that opinion. Then they declare victory.

> [Joe Weisenthal](https://x.com/TheStalwart/status/2127451946537889885): $ANT+12% Now up nearly 40% since Leopold’s (reported) letter started circulating.
>
> [Jim Cramer](https://x.com/jimcramer/status/2127534395896574192) (November 30): Celebration for ANT tonight!
>
> [Autism Capital](https://x.com/AutismCapital/status/2127555270394167791): It's over.

None of that matters. Anthropic at $74 versus $113 a week later is a big deal for Wall Street’s short term profits. It doesn’t change anything.

I have no direct shares of Anthropic.

## Quiet Speculations

[As Noam Brown reminds us, human performance is not the ceiling anywhere](https://x.com/AndrewCurran_/status/2127821015212544299) unless it is perfect, nor should we expect AIs trained on human data to only reach human levels. If AIs can match human performance they can then use their advantages to exceed human performance. Math is an obvious example.

Yes, humanity has been known to keep secrets when they are willing to sacrifice efficiency and also be ruthless in order to keep secrets. The ‘secrets tax’ is large, and larger if you want to keep things secret from things like intelligence agencies.

> [roon](https://x.com/tszzl/status/2127145154024710493) (OpenAI): humankind is horrendously bad at keeping infohazardous secrets. no matter how important they are, they spread like wildfire. months before the trinity test went off, multiple people had already leaked the design to the Soviets
>
> … speed has been the only way to deal with this; you have a secret, and it’s only a matter of time before the whole world knows the secret. you can buy yourself a few months or years using increasingly self-costly measures, but they may not be worth it if they trade off speed
>
> [Haydn Belfield](https://x.com/HaydnBelfield/status/2127165484311494770): The soviet bioweapons program is probably the best counterexample. Tens of thousands of employees at dozens of facilities - secret for 16 years, the “greatest intelligence failure of the Cold War”.
>
> Many smaller nuclear weapons programs were very secret - Israel, South Africa and Iraq for example. If you want a ww2 example, Bletchley Park was kept secret for 30 years.
>
> *Young techies at SF house parties* are horrendously bad at keeping secrets

Anthropic actually does a decent job at retaining many of its secrets. But if it wanted to play in the major leagues and keep things actually fully secret, that would carry a very different price tag.

[OpenAI has made its crypto research need-to-know](https://www.theinformation.com/articles/openai-tells-researchers-steer-clear-cryptography-breaking-math?rc=tv1dv6). I would not rely on that holding.

## Situational Awareness

The Situational Awareness (Leopold Aschenbrenner’s hedge fund) Q3 2026 LP letter has a lot of very bold claims in it. They have gold, most real estate, Apple, Microsoft and Nvidia losing most of their value in the face of superintelligence, but the world will mostly be fine so make sure to make the right investments. [Refine looks at 19 substantive issues](https://www.refine.ink/blog/situational-awareness-lp-q3-2026-letter). [Several mocked the real estate claims](https://x.com/nabeelqu/status/2126545451105038543).

Say what you want about Situational Awareness, as in the hedge fund run by Leopold Aschenbrenner. Mistakes have most certainly been made and they are not situationally aware of key aspects of risk management and adversarial market forces. But in terms of AI macro factors, in terms of what is actually happening, they are situationally aware. The market is not.

> [Benjamin Todd](https://x.com/ben_j_todd/status/2127878072968053007/history): Broker forecasters of hyperscaler capex. They’re actually redoing the solar graphs!

I am going to go ahead and expect us to continue to be closer to that brown line.

> [Jon Turek](https://x.com/jturek18/status/2127092260869476651): I think something this [Situational Awareness] LP letter represents is the implicit cultural tension between the street and the valley at the moment. In the valley, the bigger risk is missing a right tail outcome, and on the street the existential risk is getting caught in the left tail.

There are clear real issues with the letter.

The central issues are, based on what I saw:

1.  Leopold believes in superintelligence in some ways, but then still treats it as an economic problem of who gets value capture, rather than being the transformative and existentially risky force it would be in such cases. If the things he is predicting come to pass then things would quickly get much crazier.

2.  Leopold assumes businesses whose existing moats won’t survive will head towards zero, as if they will be unable or unwilling to adjust, or to leverage their current positions, except specifically for AI labs.

3.  Leopold expects most businesses to lose their profits within a few years due to competition from superintelligence, but then complains that valuations are low. You cannot have it both ways.

4.  Overconfidence in others reaching the same conclusions quickly and not running into reversals and not facing adversarial market forces and so on, not enough evidence that they have learned the right lessons.

5.  Generally trying to be too aggressive and too cute, whereas it would be better for those who believe in such a thesis to invest more capital with less leverage in it in less risky ways, rather than less capital in more risky ways.

6.  Discounting of various advantages of existing businesses, in the types of worlds implied by what is being calculated.

7.  Claims about ‘what the market is believing’ that imply the market is thinking in these terms at all, as opposed to being totally out in left field and not aware.

> [Peter Wildeford](https://x.com/peterwildeford/status/2127122602732695842): Yeah I do think Leopold is accurately describing the pace of the technology and investing accordingly, but I think he’s completely missing the social/political response to these developments.
>
> Like the world in which ultraintelligence puts everything to 0 in the next two years seems to basically not exist - I think this world either (a) involves basically everyone including Leopold going to 0 because ultraintelligence just takes over or (b) involves a strong policy response because normal people don’t like option a.

Yep. If everything goes to zero then you are missing the biggest ‘goes to zero’ issues.

Where Leopold is right is directionally, and in observing that the market does not understand or take into account what is happening.

It is not so difficult to make money in a situation like that, which is how Leopold has done so well despite huge mistakes and setbacks.

Thus, while Leopold’s letter has issues, it is vastly superior to the alternative Wall Street approach of entirely ignoring these factors.

## The Plan Is No Plan

The sooner more people realize or admit this, the better. When people say a bunch of buzzwords and applause lights and shibboleths about wanting a good AI future, presume they have no idea how to bring that state about, nor any idea what that state would look like, nor any idea of how that state would function or be stable.

Sometimes they will have one of these three things. Occasionally maybe even two.

> [Fin Moorhouse](https://x.com/finmoorhouse/status/2126741760735138163/history): I think it’s easy to underrate the extent to which smart people working in AI (including decision-makers at AI companies) just don’t have especially coherent or thought-through beliefs at all on questions about where things are heading after AGI, or what to do about it.
>
> Partly, there just aren’t really strong pressures to form beliefs (on big-picture questions) which hold together on close inspection. Most people don’t go around trying to interrogate one another’s worldviews.
>
> So the rewards to consistency are relatively low, and the costs are also high: forming consistent and well-informed views on AI is really difficult! Indeed, many people who make good-faith attempts end up with views which sound crazy, and it’s easier to dismiss such conclusions (and sound prestigious and clever doing so) than to try to form a coherent model of the future in the first place.
>
> Because of this, I think it’s often productive to understand beliefs on AI as being majorly shaped by social forces, like perceptions of what sounds high-status. … Thus, on normative and descriptive questions about AI, we shouldn’t underrate how easy it is to think at the level of fairly shallow slogans.
>
> … Still, it’s worth accounting for all this in interpreting communications from impressive AI people: very often there is no hidden ‘plan’, or any especially deep or thoroughly considered set of beliefs at all.
>
> [Nate Silver](https://x.com/NateSilver538/status/2126805431645295092): Agreed, I think it's deeply underrated how much AI executives/researchers are (flawed, like the rest of us) human beings and are kind of winging it under a basically unmanageable amount of stress/pressure/responsibility. (Also true for influential people outside AI fwiw.)

## Quickly, There’s No Time

[Anthropic affirms that by the holidays they will have a progress report](https://x.com/Sam_McCandlish/status/2127635158727844143) on the pace of capabilities improvements and updated risk assessments and mitigations.

[UK AISI tells the Prime Minister that AI R&D](https://x.com/rowlsmanthorpe/status/2127425956226732397) is close to being automated and capability advances are accelerating.

> [Josh :)](https://x.com/jfonsecarivera/status/2126902699941908856): [the state of the ai debate is that the slow timelines guy](https://x.com/tszzl/status/2126931087838552540) [Ege] thinks there’s a 20% chance of superintelligence by 2029.

Meanwhile, there are those who take ‘60% in three years’ and interpret this, even in advance, as ‘if it does not happen within one year then everyone associated with similar views is permanently discredited.’ It now takes on the order of a month for people to start claiming progress has permanently stalled. Be smarter than this.

[The UK requests METR’s unredacted report on AI R&D acceleration at Anthropic](https://x.com/AndrewCurran_/status/2126340522021458217).

[Google DeepMind head Koray Kavukcuoglu attributes](https://x.com/AndrewCurran_/status/2126950035145560537) [their new wave of models to recursive self-improvement](https://www.ft.com/content/f39caa56-dcac-4a01-83d2-64979e5709b1?syn-25a6b1a6=1). They are racing.

> [Stephen Morris](https://www.ft.com/content/f39caa56-dcac-4a01-83d2-64979e5709b1) (FT): Kavukcuoglu attributed [DeepMind’s](https://archive.is/o/joJiw/https://www.ft.com/stream/9c55489a-6ba2-4360-91d9-7e96db22af73) recent leap in capability and faster “cadence” of model releases to advancements in recursive self-improvement, a technique that allows AI systems to upgrade themselves. However, he stressed Google would never completely relinquish human oversight, wary of losing control of a rogue superintelligence.
>
> … Kavukcuoglu said building AGI, a theoretical point at which AI can match or surpass humans at most tasks, remains the lab’s “north star”, even if there is “no concrete definition of what that is or what it should be”.

[Guess which graph is back. Tell a friend](https://x.com/scaling01/status/2123882452938871241). The doubling time is 3.6 months, versus the 3.8 months METR infers from OpenAI’s internal-research data.

> [METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/#overview): We think that current public evidence is insufficient to rule out drastic AI R&D acceleration in the next couple of years. By drastic AI R&D acceleration we mean a situation where capabilities improve so quickly that humans are no longer able to meaningfully understand, assess, and react to catastrophic risks posed by new AI systems.
>
> [METR](https://x.com/METR_Evals/status/2123864981506798012): We've been working on understanding model capabilities beyond what our prior time horizon tasks could capture. Today we’re sharing a research update. We find that AI R&D-relevant capabilities are improving rapidly and are getting harder to measure.
>
> … To better understand AI capabilities, we extended our time horizon suite with additional cheaply-verifiable tasks, and added tasks that are hard to verify or require judgment. We tested public models up to Opus 5.5 and GPT-6 Astra on these new and existing tasks.
>
> … For a given task length, agents do somewhat worse on costlier tasks, but doubling times are similar on cheaper and costlier tasks. Frontier performance on our costlier tasks is closer to what OpenAI reports for its internal research use.
>
> Across our TH1.1 and TH2 tasks, frontier time horizons have doubled roughly every 3.6 months (95% CI 2.1 to 4.9), similar to previously-reported trends. Naively extrapolated, 50% time horizons would reach the longest tasks in this suite (200 hours) in July 2027.

> [METR](https://x.com/METR_Evals/status/2123865040709468503): We used this index to look for trend changes. We can see anything from slight deceleration to moderate acceleration depending on methodological choices. Our data only uses public models up to September, so is not directly comparable to the “2x acceleration on AECI” result.

There’s a lot of work that goes into all this. [As Tenobrus observes](https://x.com/tenobrus/status/2123893127119593758), the whole thing is structurally hard to interpret and unintuitive, and there’s a lot of fiddliness that goes into getting the graph to exist. But the core results look reasonably robust.

You can see the contrast between the graph above, which is clearly close to linear on its log scale, and [the AECI chart](https://thezvi.substack.com/p/ai-r-and-d-is-accelerating-towards) of Anthropic models, with internal models in orange.

The harder it is to turn a task into an RL training environment, or the harder it is to estimate task difficulty, the worse the models do at the task. There is lots of additional detail in the full report.

At this point, seeing a graph where capabilities steadily improve on a log scale without limit triggers a sigh of relief that the situation is not escalating even quicker. That still points to achieving critical mass soon by the standards of 2025.

## The California AI Safety Report

This took a few weeks to get to, but I finally got to read **[the California 2026 report on AI Safety](https://www.govops.ca.gov/wp-content/uploads/sites/11/2026/11/FINAL_-AI-Safety-in-2026-and-Beyond-v2.pdf)**. It is an excellent report, far better than I expected.

> [Jasmine Wang](https://x.com/j_asminewang/status/2123471358919364736) (Former OpenAI, former UK AISI): California’s new AI safety report is the most serious policy proposal for recursive self-improvement from any government I’ve seen. Very exciting!
>
> It recommends the procedural machinery to actually slow down if & when we need to: verified compute disclosures for automated AI R&D, standby authority to cap that compute, emergency shutdown powers, mandatory loss-of-control reporting, and broadened whistleblower protections.
>
> You can’t pace what you can’t see. If implemented, this would let the state see, and then act.
>
> I hope the legislature moves on this when it’s back next month—AI developers seem on track to recursive self-improvement within 6-12 months, so we need these mechanisms practiced and working ASAP.
>
> [Nat Purser](https://x.com/NatPurser/status/2123263975450452318): i already issued a formal Nat Purser™️ take on Gov. Newsom’s AI safety recommendations but, to reiterate:
>
> they significantly exceeded my (high) expectations.
>
> they were clearly crafted by people who get what’s at stake. so instead of crashing out, you should simply lock in.

[As previously covered](https://thezvi.substack.com/p/ai-195-opening-bell), [Jason Wolfe](https://x.com/w01fe/status/2123133971966104021), [Charlie Bullock](https://x.com/CharlieBull0ck/status/2123130329489899881/history) and [Sneha](https://x.com/SnehaRevanur/status/2123129144427028939) Revanur and Nathan Calvin, among others, were also strongly positive on the report.

The effort to turn this into law will have the support of the new governor.

> [Xavier Becerra](https://x.com/XavierBecerra/status/2123599586896024028) (Governor-Elect, California): I intend to strengthen California’s AI safety laws, and build Californians’ trust in AI technology.
>
> My administration will work closely with the Legislature to put more robust standards, independent verification, full incident reporting, and real shutdown authority into law.
>
> Californians deserve AI technology that works WITH the people, FOR the people.

The eyes are on the prize. I am used to accepting even minor progress towards saying the thing, and on page 3 they say the thing, if not fully the entire thing, while intentionally not dealing with a variety of other secondary issues (see page 10):

> Our consultations with a range of AI experts underscored that the push within AI
> companies to automate model development and pursue recursive
> self-improvement may create risks at a pace that exceeds the capacity of
> government officials to respond.
>
> The federal government’s approach of relying on voluntary company
> commitments rather than actual legislation is not enough to address significant
> safety and security concerns. Strengthening the state’s AI governance and
> guardrails has never been more urgent.
>
> California is uniquely situated to fill this gap.
>
> … Loss-of-control incidents, once the stuff of AI theory, now occur with disturbing frequency.
>
> … Most concerning, the use of AI to automate AI research and development (AI R&D) is growing, increasing risks exponentially by accelerating the speed of development even further and making human oversight even more challenging.
>
> Companies already use their most advanced AI models to help build the
> models of the future. This feedback loop could eventually become
> self-sustaining – a process called recursive self-improvement (RSI). Without
> immediate action, RSI could outpace human oversight and control, creating
> unprecedented risks. Although experts and the public voice overwhelming
> support for independent assessment of AI risks, the ability to shut down dangerous models, and the monitoring of RSI, the federal government has yet to take meaningful action.
>
> … (p23) Deployed models reach millions of users, but a powerful model can be
> dangerous before it is released, because its weights can be stolen, insiders can
> misuse it, and a misaligned model can cause harm during training or internal
> use. Yet under current law, the decisions to train, use, and release models are
> up to the developer.
>
> Among the experts we spoke with, there was broad consensus that a model
> should not be trained past a capability threshold, deployed internally, or
> released until the developer has demonstrated that its risks are acceptable, with
> confirmation by an independent party.

The more I survey the landscape, the more I worry that yes we are counting on California. Only California has the credibility and position among the states. If it leads, other states will follow. The Federal Government in theory should do it, but anything they do requires enforcement by the White House to be effective, and puts that power in their hands, and Trump is obsessed with the stock market and in bed with Nvidia. Democrats can block any attempt at preemption. Gotta get real.

So what are we going to do about it?

First, establish basic standards. No more of this ‘choose your own adventure’ BS.

> - The state should establish baseline standards for safety, security, and
>   transparency that all large frontier AI developers must follow. Independent
>   Verification Organizations (IVOs), meanwhile, should have the flexibility to
>   determine and update technical specifications for meeting the standards
>   as AI technology evolves.​

Last time around with SB 53 there was no political will to dare suggest actual safety standards. Even getting ‘the labs each choose their own standards’ involved people calling bloody murder. What resulted? Anthropic and others submitted fake standards rather than their true RSPs. No more mister nice guy.

> - The state must have an immediate and ongoing line of sight into the
>   possibility of recursive self-improvement (RSI) with the authority to cap its
>   development and use if needed.
>
>   - Developers should have to report key metrics on their automation of AI R&D, including the share of compute they are devoting to this purpose. As the state stands up a system of IVOs, the very first responsibility of the IVOs should be to verify these metrics and assess the risks as they grow. If the state assesses that the automation of AI R&D above a certain level may result in catastrophic risk, the state should have authority to cap the development and use of RSI.

You know what isn’t cool? (Fining a trillion dollar AI lab) a million dollars, which is the maximum fine per violation under SB 53. Even then, people cried murder.

You know what is cool? The authority to cap development and use if needed. Yes.

> - ​Every large frontier developer must submit to ongoing oversight by
>
>   licensed independent verification organizations.
>
>   - IVOs must have full access to the people and information they need to run tests and make informed judgments on the risks of a developer’s frontier AI models.
>
> - If an IVO determines that it cannot, using its approved methods and
>   technologies, attest to the compliance of a developer’s models with
>   government standards, the government must have the authority to order
>   corrective action.

Yes. Common sense stuff. [Have someone watching](https://thezvi.substack.com/p/openai-somewhat-embeds-good-evaluators), and if they cannot verify the situation you step in. Alas, almost no one felt then how they would inevitably feel now, so even such basic things are only possible now.

> - Stand up CalCompute with a surcharge on fees that model developers pay for IVOs​

I do admire the commitment to the CalCompute bit. Sure, go ahead, I guess.

> - The thresholds for critical incident reporting must expand to capture all
>   serious incidents.​
>
> - Models that are capable of actions that could result in catastrophic risk
>   must be treated as frontier models and required to report incidents.
>
> - Reduce the reporting timeline for critical safety incidents [to 48 hours].
>
> - Every large frontier developer must create a Risk Containment Protocol
>   (RCP), tested and verified on an ongoing basis by an IVO, to show they
>   are capable of shutting down models in case of emergency.
>
> - The RCP should specifically address potential failures of the shutdown
>   procedure and how the developer is addressing them.
>
> - If the danger from a model is imminent and the developer refuses to take
>   action to contain the danger, the state should have authority to order an
>   immediate emergency shutdown.

Do you remember when we said ‘maybe people should report and maybe even be responsible when bad things happen’ and people complained about how horrible it might be that one could technically be responsible for a billion in damages without you having really done anything wrong?

After we realized that there was technically no obligation to report [the Hugging Face Incident](https://thezvi.substack.com/p/what-happened-openai-and-huggingface), there was a bit of a realization that yeah, ‘report this’ needs to trigger without anyone having to have died and without billions in damages.

Anthropic has systematically pushed for longer reporting windows, saying shorter might interfere with the response. I strongly disagree. A period of 48 hours is more than enough to alert us, whereas SB 53 gives a window of 15 days for most incidents.

Then there is the requirement to be able to shut down your sufficiently dangerous models in an emergency. Yes, very obviously we need to be able to do this. If you cannot, for whatever mysterious reason, at least pretend that you can do this, then we need to hold you to otherwise tighter standards. White House already does impose such standards. There is a faction that thinks you should have looser safety requirements and also government subsidies if your product is impossible to shut down, rather than tighter safety requirements, and screams very loudly about this. Yeah, no.

They address the question of releasing model weights directly on pages 24-25. Such developers need to adhere to all the same rules during model development. The question is what to do about the shutdown requirements, which are impossible. Their solution is to do a cost-benefit analysis of release that incorporates consideration of the relative capabilities of existing alternatives. This seems highly reasonable.

They suggest some additional whistleblower protections on p30, such as extending them to former employees, contractors and evaluators and addressing NDAs. Good.

This is the risk threshold they suggest, which seems not crazy on a first read:

> IVOs should be asked to conduct rigorous audits and risk assessments and reach a considered judgment about whether the required standard is met – for example, whether risk of catastrophic harm is or is not significantly higher than would exist in the absence of the model.

## The Quest for Sane Regulations

> [Face The Nation](https://x.com/FaceTheNation/status/2127089758652240195): Rep. Brian Fitzpatrick (R-PA) says “there absolutely has to be guardrails” on the development of artificial intelligence, telling @nancycordes , “If not, we’re going to end up in a very, very dangerous place, not just in America but in the world.”
>
> “This has got to be something Congress does,” he says, adding, “It’s got to be a global solution because if the United States companies puts guardrails on and China does not, I think the outcome there is obvious as to what will happen.”

If you are a frontier AI lab employee, and thus have the credibility that comes from that, and do not want to quit, then you should still make your views known directly to policymakers. Do not trust your lab’s government relations team to agree with you:

> [Garrison Lovely](https://x.com/GarrisonLovely/status/2127496536250597393): A researcher at a frontier AI company told me that when they told policymakers in DC their views, the reaction was, ‘this is the opposite of what your government relations people tell us.’
>
> If you work at an AI company, you should get in touch with policymakers directly. Your company’s lobbyists do not exist to accurately represent how risky the people building this technology think it is. Letting them or your executives speak for you is letting them misrepresent the situation.

Claims about Washington DC:

> [Severin Field](https://x.com/sevdeawesome/status/2127627027503042606): washington dc is not taking the riemann proof lightly
>
> asked a guy on the metro “what are your thoughts on the riemann proof?”
>
> he took out one airpod and said “what”
>
> i was like “you know, i didn’t know how much to update on the METR 2x speedup, but seeing such a clear milestone get passed really got me”
>
> just the mention of this stuff made him too anxious to speak, i think.
>
> so i said i know man, “what?!” is my reaction to all this too, and then asked him what his p(doom) is. he then said “i have no fucking clue what you’re asking me” then he got off the metro. people are not handling all this news well. it’s really affecting us. all of us.

Across the pond, they seem to get it.

> [Andy Burnham](https://x.com/andyburnham/status/2127495269231247585) (Prime Minister, UK, and his AI): We could be approaching a tipping point where increasingly powerful AI systems are able to improve themselves with little or no human direction.
>
> That is a line we cannot simply allow technology to cross unchecked. Humans must always remain in control of AI.
>
> That means being able to understand when AI is going wrong and step in. It means developers being transparent about the risks they are seeing. It means independent experts being able to test the most powerful models. And it means ensuring this technology is developed for the benefit of the public, while keeping its most dangerous capabilities out of the hands of bad actors.
>
> No country can do this alone.

##

## Chip City

[As you would expect, Nvidia is considering changing the board](https://x.com/rogoswami/status/2127432715947610396), which is code for ensuring dominance by Jensen Huang loyalists. You come at the king, you best not miss, at least if you want to keep the ability to come at the king. You might not.

Also, it turns out that Jensen Huang lies about what is technically feasible, as evidenced by Nvidia saying chip location tracking might be infeasible and take a decade to build, and then being the one doing it and then being the one doing it. Don’t get me wrong, I am happy that they are doing this. We shouldn’t let this persuade us to not otherwise enforce export controls, but it is good that they are doing this.

> [Diego Areas Munhoz](https://x.com/Dareasmunhoz/status/2127407931721413055): News: [Nvidia said it’s expanding its export control compliance](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs) - a day before JENSEN comes to the Hill
>
> It’ll require a geolocation tracking tool for non US neocloud providers (a direct response to Chip Security Act).
>
> Also announced two new roles focused on national security.
>
> [Ari Kagan](https://x.com/AriKagan_/status/2127462787341341164): Old enough to remember when Jensen pretended that geolocation tracking for chips might be technically infeasible and would take 10 years to develop. I am 6 months old.

Nvidia under Jensen Huang is an absurdly hostile bad actor until proven otherwise.

> [Eleanor Mueller](https://x.com/Eleanor_Mueller/status/2127955731190251838): House Foreign Affairs ranking member Greg Meeks says Nvidia’s Jensen Huang admitted to deleting some of his correspondence with Trump, “but committed not to erasing anything moving forward.”
>
> [Amir Efrati](https://www.theinformation.com/briefings/nvidia-ceo-gave-answers-china-left-devices-unattended-mistress-u-s-reps-said?rc=tv1dv6) (The Information): Nvidia CEO Jensen Huang declined to answer many questions posed by the U.S. House Foreign Affairs Committee related to his company’s China business and said often that the company’s chief lawyer, Tim Teter, had more information, two U.S. representatives said following hours of closed-door testimony by Huang.
>
> “By no means” did the committee get the answers it was hoping for, Brian Mast, chairman of the committee, told a gaggle of reporters late Tuesday. “Where Jensen claimed a blindness to so many things going on, it was stated that, very, very frequently, that [Nvidia General Counsel] Tim Teter would have been the decision maker or the person that handled that,” he said.
>
> [Leo Schwartz](https://www.theinformation.com/briefings/nvidia-ceo-jensen-huang-admits-mistakes-denies-smuggling-house-testimony?rc=tv1dv6) (The Information): Nvidia CEO Jensen Huang admitted in congressional testimony Tuesday to “serious mistakes” in his personal life, including multiple affairs, but insisted that Nvidia has complied with export control laws and never sold advanced AI chips to customers it believed would divert the hardware to China.

Are you kidding me? Oh well, it’s 2026.

Nvidia consistently, at bare minimum, [openly ignored extremely blatant warning signs](https://thezvi.substack.com/p/jensen-huang-really-liked-selling) that their customers were intending to smuggle the chips to China, or to allow Chinese customers to use them. Jensen Huang then lies about it. And they have used every trick and lever available to engage in such sales as much as possible, even when they had plenty of demand elsewhere.

> [Lorand Laskai](https://x.com/lorandlaskai/status/2127751823423377502/history): When officials asked Nvidia to do due diligence on customers using H200s, Nvidia GC Tim Teter claimed his company wasn’t big enough to invest in compliance.
>
> “We are not a big business,” he said. “We have a small team.”
>
> Nvidia was worth $4.5 trillion at the time.
>
> [One of many great nuggets in NYT’s story this morning on Nvidia’s compliance program](https://nytimes.com/2026/12/01/technology/nvidia-huang-china-warning-signs.html?smid=nytcore-ios-share).
>
> [Ana Swanson, Paul Mozur and Tripp Mickle](https://www.nytimes.com/2026/12/01/technology/nvidia-huang-china-warning-signs.html) (NYTimes): By the summer of 2025, Nvidia says, it had put a Singaporean company called Megaspeed on a “block list” of firms it would not do business with.
>
> … Even so, Jensen Huang, Nvidia’s chief executive, had plans to see her.
>
> … Shipping records show that more than $800 million of A.I. technology containing Nvidia chips went to Megaspeed within the next eight months despite the sales block.
>
> … These events were part of a pattern in which Nvidia ignored warning signs that customers like Ms. Huang had ties to China even as the United States was trying to restrict advanced A.I. technology from reaching its biggest competitor for global supremacy in the field. Over and over, the Silicon Valley chip maker put conducting business as usual over U.S. policies designed to limit China, according to an examination by The Times.
>
> … “There’s no evidence of any A.I. chip diversion,” Mr. Huang said last year.
>
> … “They claimed to have a compliance regime that made smuggling impossible,” said Mr. Allen, who took notes during the meeting.

The article then details Nvidia’s security practices, as actually executed. Evading them is not difficult. This is by design. This is the company that claimed to be too small to enforce the law, while literally being the most valuable company on Earth.

[I encourage you to read the whole thing](https://archive.is/tP9Qj). The details do not make it better.

I mean, jail? Straight to jail?

It was all for nothing. [Nvidia’s CFO says the export controls won’t affect revenue growth projections](https://www.theinformation.com/briefings/nvidia-cfo-export-controls-affect-revenue-growth-projection?rc=tv1dv6). That means either the controls cost Nvidia little because they have other customers, or they cost Nvidia little because they have no intention of complying for real. Which is it?

Contrary to Jensen Huang’s previous claims, Trainium and TPUs have now been tested on InferenceX/AgentX, [and the tests say they offer better performance per dollar (1.2x to 2.5x) than Nvidia](https://x.com/SemiAnalysis_/status/2125867835050111357).

[Amazon is getting ready to sell Trainium chips](https://www.bloomberg.com/news/features/2026-11-29/amazon-s-ai-chip-ambitions-set-it-on-a-course-to-compete-with-nvidia?srnd=homepage-americas&sref=vuYGislZ) externally. Trainium is harder to use because it lacks CUDA, but that edge degrades over time as AIs write better software, and once you get it working Trainium plausibly provides better value per dollar, as affirmed by the InferenceX/AgentX tests.

[People talk as if Huawei’s Ascend chips are the threat to Nvidia](https://x.com/snlyngaas/status/2125978419179454738), but they are very obviously in at best fourth place behind Amazon and Google. Amazon and Google are the most important threats to Nvidia’s business model and dominance, not Huawei.

[Trump agrees China should not have access to Nvidia Blackwells](https://x.com/peterwildeford/status/2127174012539215951).

Common sense on chips:

> [Tom Cotton](https://x.com/SenTomCotton/status/2128267468648939970) (Senator, R-Arkansas): Getting China hooked on our chips so they don’t develop their own isn’t a credible argument.
>
> China won’t become hooked on American chips. They will use our best technology to get ahead while they try to develop their own.

[Trump is serious about extracting the blood money](https://www.semafor.com/article/12/01/2026/trump-serious-about-nvidia-stake-as-white-house-monitors-huang) from Nvidia, as in the government being given an equity stake in exchange for Trump’s [forcing them to rehire Jensen Huang](https://thezvi.substack.com/p/jensen-huang-reinstated-as-nvidia). I hear we used to be a Republic, and occasionally things mattered. Oh well.

It seems nothing matters and it worked so none dare call it treason, but yes, [we found Nvidia Blackwell chips in a Shanghai data center linked to Alice Huang](https://www.bloomberg.com/news/articles/2026-11-27/nvidia-blackwell-chips-turn-up-at-china-site-tied-to-alice-huang?srnd=homepage-americas).

[Nvidia adds three compliance and security roles](https://www.theinformation.com/briefings/nvidia-adds-three-compliance-security-roles-report-huang?rc=tv1dv6) that will report directly to Jensen Huang, who has decided that if he could be fired he did not have enough direct reports, and also that he definitely wants the compliance and security people reporting directly to him for reasons you can speculate on.

[Huawei’s production is 4% of Nvidia’s](https://www.nytimes.com/2026/11/26/business/huawei-trump-china-ai.html?smid=nytcore-ios-share) and at lower quality, and they are already pushing maximally hard so more pressure won’t speed them up. They are not expected to match current output until 2030, at which point Nvidia’s output will be vastly larger.

[Joshua Yang goes to Shenzhen to check for export-controlled](https://www.washingtonpost.com/world/2026/11/25/top-nvidia-chips-are-still-offer-china-despite-us-ban/?pwapi_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJyZWFzb24iOiJnaWZ0IiwibmJmIjoxNzk1NTgyODAwLCJpc3MiOiJzdWJzY3JpcHRpb25zIiwiZXhwIjoxNzk2OTY1MTk5LCJpYXQiOjE3OTU1ODI4MDAsImp0aSI6ImRjN2IwMDllLWFkMzEtNDViZC1hNDBlLTdiZTZkY2QyYjgyOSIsInVybCI6Imh0dHBzOi8vd3d3Lndhc2hpbmd0b25wb3N0LmNvbS93b3JsZC8yMDI2LzExLzI1L3RvcC1udmlkaWEtY2hpcHMtYXJlLXN0aWxsLW9mZmVyLWNoaW5hLWRlc3BpdGUtdXMtYmFuLyJ9.jF3hc_e28ZcCrJ5Y8OmlgXSYteCO7jDAMSZ9yQp6kJg&itid=gfta) Nvidia Blackwell B300s, [finds a server containing eight of them relatively quickly.](https://x.com/joshuaqyang/status/2125552981680758836) The quoted price was about $3 million, versus a Western price of about $500k-$600k. That is not the worst result, as the correct price is not infinite and the correct number of smuggled chips is not zero. It also is not a great result.

[Nvidia and SpaceX announce the Nvidia Space Computing platform](https://x.com/SpaceXSI/status/2127749329909911850).

[China issues export controls on robotics](https://x.com/kyleichan/status/2127468278641729929). I see why they would do this. As opposed to our tariffs on robot components, which make no sense.

## The Week in Audio

[My latest podcast interview, for the AI Alignment Podcast](https://www.youtube.com/watch?v=NveZjKSquD8).

Dwarkesh Patel hosts Ege Erdil and Daniel Kokotajlo [to discuss what should be done next](https://www.dwarkesh.com/p/daniel-kokotajlo-ege-erdil), with a lot of agreement throughout but also big disagreements. Ege Erdil continues to be a successionist, trying to convince us that AIs should count as our descendants. He’s still the Long Timelines Guy, but that now implies a mid-single digit chance of doom within a few years even by his standards, and by my own standards his p(doom) is very high because his good scenarios sound like doom. He simultaneously thinks 15-20 years to automate everything, but that AI will be able to complete arbitrary video games (including e.g. GTA VI) within a year. I don’t see how you can think both those things at once.

Ege seems to consistently think the entire alignment problem is prosaic.

One thing I noticed was that Ege pointed out that we hadn’t had a big ML breakthrough in 10 years, thus everything is gradual and fine. As opposed to, this is what progress looks like when you go 10 years without a big breakthrough. Imagine what would happen if we suddenly got one.

## People Just Say Things

[The complaints about newly minted NYT columnist Jasmine Sun not disclosing](https://x.com/pitdesi/status/2126397695913082986) that she got a ~$50k fellowship from eBay founder Pierre Omidyar, whose investment vehicles had put $1.5 million into Anthropic stock, are deeply, deeply stupid.

[The economist-style replies from Cowen, Imas, Krier and others](https://marginalrevolution.com/marginalrevolution/2026/11/a-simple-observation.html) to explain ‘why did Anthropic stock go down on the day they proved the Riemann Hypothesis?’ only demonstrate that the market is not AGI-pilled and has no intention of reflecting future AI capabilities or their implications, or even the implications of current capabilities unless they can be measured sufficiently directly and financially.

[New York Times article on AI, mostly about successionism](https://www.nytimes.com/2026/11/27/magazine/ai-silicon-valley-human-extinction.html?smid=tw-share) but also it is The New York Times so they’re happy to skewer various tech-adjacent ideas along the way.

[Please speak directly into this microphone:](https://t.co/6MEDuOPcue)

> [Robin Hanson](https://x.com/robinhanson/status/2127155210728394885): Many focus today on if they’d prefer our current modern culture to an AI dominated one. But our current world is on track to fall and be lost. Do you really prefer that over whatever cultures free AIs would evolve?

[Also Robin Hanson, plus Ben Goertzel](https://x.com/robinhanson/status/2128286414060274055), reminding you that it is fine for AIs to be smarter than us and determine the future, because the future was never ours anyway. I mean, why did you think the universe should have value to you? That you should be able to get things that you care about? Such arrogance. Or you can tell such people no. Remember that there are those who will respond to ‘[humans must be in control of the future](https://openai.com/index/people-must-remain-in-control-of-the-future/)’ by being against this.

[David Sacks once again accuses](https://x.com/DavidSacks/status/2127475954708557835) Anthropic of things Anthropic is not attempting to do, in this case through claiming that a 10^25 FLOP threshold would hit numerous additional companies, whereas ‘today’s actual frontier models are trained on ~10^27 FLOPs.’ Then he in eye-roll fashion accuses this of being ‘even sneakier.’ I have it from a source that would know (but of course could simply be lying?!) that Sacks is wrong about this, and that to reliably hit frontier training runs you indeed have to have the threshold at 10^25.

[Brivael Le Pogam goes after Dario’s essay](https://x.com/brivael/status/2127406769781481864) because Dario wants there to be regulators and risk management to prevent AI taking over, and regulations and states are always bad because (translated to my language) public choice theory and Hayek so the public should never choose anything and we should sit back and hope the equilibrium is kind to us. [Except he makes that case by letting AI take over writing his critiques](https://x.com/willdoingthings/status/2127593876328476728).

## Standing Corrected

> [Nate Silver](https://x.com/NateSilver538/status/2126303613043593418): I think probably you should give amnesty to people who understated AI progress and have sort of quietly adjusted and moved on given new evidence, but not if they’re still claiming to be right or vindicated, we’ve passed the deadline for that, sorry.

Now, more than ever:

1.  "I was wrong" - full pardon, all good, let's go

2.  Quietly changes to correct view - quietly happy, bygones, etc

3.  Tries to actively have it both ways - yeah, no

This is true from many angles. And yes, I don’t know when the deadline was to take the first AI pill, but that deadline has now passed.

## Vitalik Buterin Answers Scott Alexander on SURA

A few weeks back Scott Alexander put out a post ‘[Against SURA](https://www.lesswrong.com/posts/xikGZ8fuhdG6DApAo/against-sura),’ opposing the idea of telling those building superintelligence (which they don’t know how to build safely, and which will likely get us killed if they build it) to, oh I don’t know, stop doing that. SURA is Scott’s coinage and stands for Stop Unilaterally, Raise Awareness.

This prompted several response posts pushing back against him, **[including my own](https://thezvi.substack.com/p/scott-alexanders-against-sura-seems?open=false#%C2%A7scott-alexanders-core-claims)** in which I found Scott’s post deeply confused. Most people I respect, and most of those in the rationalist community who responded to Scott’s post, were and are strongly opposed to it.

Vitalik Buterin, who works on longer time cycles, [has now issued his response](https://vitalik.eth.limo/general/2026/11/28/contra_scott_on_sura.html). He, too, is against Scott’s post. [Scott’s short version response to Vitalik is her](https://x.com/slatestarcodex/status/2126935465756622956)e, and also [see this exchange between Rob Bensinger and Scott Alexander](https://x.com/robbensinger/status/2126952179613532471).

> [Oliver Habryka](https://x.com/ohabryka/status/2126722138195521682): Thanks Vitalik for putting to words a lot of what I’ve been hoping to say about Scott’s recent takes on how to navigate the world building very powerful AI systems.

I thank Vitalik for his contribution, and you should read the rest of this in light of that. I also found many aspects of his response frustrating, although none in ways that surprised me given what I already know about Vitalik.

Vitalik quotes Suhail being maximally hostile and accelerationist on the left, and contrasts it with Scott’s attitude on the right calling to preserve the ability and optionality of our AI labs to solve alignment in time, in what I take to be one of the two central points:

> [Vitalik Buterin](https://vitalik.eth.limo/general/2026/11/28/contra_scott_on_sura.html):
>
> The two plans have a very different tone - the one on the left openly domineering and jingoistic, and the one on the right wise, carefully-considered and trying hard to do the right thing in the face of very unfavorable incentive structures. But functionally, the two plans amount to basically the exact same thing. Powerful AI is dangerous, we are the good guys, and so we should accelerate to build powerful AI so that we have more space to do the needed good things before the bad guys get to the level of capability where they can be truly dangerous.
>
> As you might have gleaned from the tone of my writing so far, I feel very uncomfortable about both of these plans. And yet, Scott Alexander, the intellectual I have looked up to and considered one of my top-five heroes ever since I was a teenager, is on the other side of this debate from me. In this post, I will try to explain why I disagree.
>
> Scott had beautiful high-minded ideas on morality in the 2010s, ideas that deeply imprinted themselves on me and became a cornerstone of my own philosophy.
>
> “Plan C” is the exact opposite of those ideas.

Vitalik then proceeds to roast Scott by citing Scott, always a fun genre, but then I think gets something big importantly wrong.

> [Vitalik Buterin](https://vitalik.eth.limo/general/2026/11/28/contra_scott_on_sura.html): From their internal perspective, this plan makes perfect sense. As far as I can tell, both from reading Scott’s post and from private conversations from people tangentially involved in this whole situation, there are two main beliefs that push toward this conclusion:
>
> - **Alignment is not** ***that*** **hard**. It’s hard enough that if you’re sloppy (ie. not alignment-pilled) you’ll fail and screw up, but it’s easy enough that an alignment-pilled company can totally manage it.
>
> - **The bigger risk is less misalignment, more misuse** - either malicious people or malicious governments using powerful AI to launch cyberattacks, political manipulation attacks, super-viruses or slaughterbots.

The first bullet point is approximately correct. For it to make sense to continue building AI as fast as possible, you need to believe alignment is a prosaic problem solvable on the ‘let AI align AI’ plan so long as you exhibit operational excellence. As in, you think Anthropic, OpenAI or Google has a chance to pull it off.

If alignment is even easier than that (which it isn’t), then great, all the more reason to go ahead fast.

Where Vitalik seems confused is the second bullet point. No, Plan C in no way depends on misuse being the important failure mode. The primary argument Scott is offering for Plan C is that you think that AIs others train will be misaligned and kill everyone. Indeed, this is the difference between Suhail and Scott, above. Suhail is trying to fight a war. Scott is trying to not lose to misalignment.

I agree that Plan C is a deeply fragile plan. So is every other plan, one way or another.

> Plan C is not like this. Plan C wishes precisely to conquer by fire and sword - and that’s the problem.

If your plan is to build the first superintelligence, that is a plan to get everyone killed.

If your plan is to build the first aligned superintelligence, one could characterize this as a plan to either get everyone killed or, if you succeed in not doing that, conquer the world by fire and sword. Certainly you would have that ability, if this ‘alignment’ was sufficiently aligned to you in particular.

In the next section, on large-coalition versus small-coalition tech, Vitalik seems to be conflating Scott (and oddly Leopold Aschenbrenner?) with rationalists in general, or even conflating either or both of those with people in AI including the labs in general, and conflating the attitude towards support for including groups or people in frontier AI development in particular, the one thing I ask you to maybe stop doing, with support for inclusivity and cooperation in basically everything else.

Vitalik then moves on to worries about distribution of wealth and power among the humans, and who is and is not in some coalition, and equates favoring one lab over another or closed source over open source to the movement to wokeness, seeing them as fundamentally similar. He equates ‘I think Anthropic should be the one to build the first superintelligence, as others are not capable of aligning it’ with ‘focusing mostly on yourself and your small tribe,’ which he nominally says is fine but frames all of this mostly as a shrinking adversarial coalition struggling for which monkey will first get the poisoned banana.

There were a lot of things I found confused or wrong in Scott’s post, and I disagreed with its central point, but I find this accusation to be highly misplaced, and missing the things that matter most about the situation.

I think Vitalik has a strong ideological belief that diffusion of power and technology, in various forms, is almost always the right move and will work out if done well. I think this instinct was trained in non-vulnerable worlds (as in, where offense did not dominate effortful defense, hence his term d/acc or defensive acceleration) and where the optimization engines in the world are humans with all that entails.

Both of these assumptions are likely to break in the baseline future scenarios, in ways Vitalik does not address. Vitalik is worried about other humans losing control because of other humans getting power rather than because of AIs getting power, or being unable to compete with AIs or AI-empowered-and-empowering humans.

This is especially clear in Vitalik’s defense of massive fraudulent distillation, and the open-weight Chinese labs that almost entirely rely on this. This seems entirely ideological and mood-affected to me, that those demanding equality and free sharing of tech must always be right, and that this justifies fraud and theft and we should assume the practical consequences would work out. I especially have no tolerance for the ‘you used copyrighted data to train so we get to steal your product’ arguments.

I also think that the ‘free culture’ advocates of the ‘original pirates’ were simply wrong. Vitalik seems to actually be arguing that if I make a movie, and then sell the movie to some people, that others are harmed by the exclusion and thus it is morally correct for them to steal it. I strongly disagree, whereas Vitalik thinks this is so ethically clear that it should override other considerations in the AI case.

If the argument is, as Vitalik later essentially puts it, ‘building highly capable AI endangers others so we should stop building it’ then we should be talking price about that, but the idea that distributional effects should be an argument for halting technological development should require a rather extreme situation to carry the day.

> [Vitalik Buterin](https://vitalik.eth.limo/general/2026/11/28/contra_scott_on_sura.html): The approach proposed by some is that the *technology* should be tightly controlled, but its *fruits* should be available to everyone - basically, the “global UBI” plan, or perhaps “universal basic ownership shares”. **The problem I see with this plan is that it has no political flywheel that naturally enforces it**.

Well, arguments that the distributional effects of AI will be so terrible that we should not build it carry a high bar, but if you believe that then we should not build it. This does not make it somehow not suicidal to distribute the technology itself in an uncontrolled way, or especially to develop it in a highly irresponsible, uncontrolled and impossible to undo way, or to do so via committing massive fraud and theft.

I agree with Vitalik that Scott’s defense against the simple deontological argument (that building a thing that might kill everyone is wrong) was quite poor.

> Vitalik Buterin (endorsed): The moral difference between racing to build super-dangerous AI, and paying for the products of someone else who is doing that, is structurally the same as the moral difference between buying oil from a country that is invading its neighbors, and joining the invasion yourself. Of course, many of us look negatively at even the former, but the latter is beyond-the-pale in a way that the former never will be.
>
> … So it may well be that there's some other reason why working at a frontier AI lab is not unethical. But "buying services from someone doing the thing is ok, so doing the thing must also be ok" is not it.

The next section, where Vitalik argues that no, the frontier labs are not doing the things that would most help win pause fights, is also convincing on its own terms. I do think it sidesteps the strong version of Scott’s argument, which is that having ‘alignment-pilled’ and leading labs in America gives us more negotiating leverage, and also those labs could potentially coordinate or start a pause on their own.

I agree with Vitalik that the Ring analogy Scott used was quite bad.

The other central point is summarized as this:

> [Vitalik Buterin](https://vitalik.eth.limo/general/2026/11/28/contra_scott_on_sura.html): At the start of this post, I showed the two main widely-held visions of where AI is going. Either it’s the new source of industrial power, and whoever controls it will utterly dominate whoever does not - and so if we don’t want a one-world hegemony it must be available to everyone, or it’s something much more powerful than even that, and might destroy everyone within three years.
>
> I personally really have no clue which world we are living in. Both sides make strong points.

[This is related to the difference between the AGI and ASI pills](https://thezvi.substack.com/p/the-three-ai-pills), but not the same.

Is it possible that you can have an ASI that can do all the things sufficiently to let the right humans indefinitely dominate the right other humans, but which is not itself existentially dangerous no matter how narrowly or widely it is distributed, and how well we control how it is used, and would not be disempowering to distribute widely due to the resulting competitive dynamics forcing the ceding of power, and the AIs rapidly getting control of the real resources and so on?

I suppose it is hypothetically possible, but it seems really hard to come up with a realistic scenario for that.

Vitalik says Plan C is ‘utterly ruinous’ in any world where economic and political power of humans continue to be meaningful concepts, and permanently so. To me this assumes conclusions and facts not in evidence. Certainly one can imagine that result, but one can imagine many other results as well.

To the extent that Plan C is automatically ‘utterly ruinous’ to such things, I would argue that any building of superintelligence, by any means, is similarly ruinous, and that would then be the core issue. The only question would be, how do you figure out how not to build it?

Finally, Vitalik asks, how much should we be willing to trade off risk of what I’d call ‘disempowerment by other humans’ versus human extinction?

Vitalik rejects pure linear utility-maximization and is okay with this, as am I.

He then offers another argument, which draws back to the general suspicion of anything that is not sufficiently open and diffused, combined with seeing doom as something that actively goes wrong rather than what happens when things fail to go surprisingly right.

> [Vitalik Buterin](https://vitalik.eth.limo/general/2026/11/28/contra_scott_on_sura.html): **I have a more practical counter-point**. Purely in an empirical sense, I think Plan C may fail, because many of the threat actors are outside of its implied threat model. Purely as an empirical matter, I believe that a leading source of p(doom) is highly prestigious, respectable and powerful organizations, that will inevitably be able to get themselves exempted from any safety guardrails.

This kind of thinking holds that doom happens when a particular bad human does a bad thing and doesn’t follow ‘safety guardrails’ and such. Whereas my view is that doom is the default if we go down the path of advancing frontier AI capabilities, that must be actively prevented. One way to prevent this is to not go down the path, or at least delay movement down that path.

I directionally agree with this:

> Vitalik Buterin: In my view, if we are still alive in thirty years, it will be for one of three reasons:
>
> - It turned out that "2020s-era AI is ‘only' as powerful as the industrial revolution" was broadly correct
>
> - AI alignment is easy / default, and in the meantime we accelerate defense successfully
>
> - We get proper international pressure for a slowdown

As in, I would say we need one of three things to happen:

1.  AI tops out not too far from here, and isn’t capable enough to get us killed, because it simply was never going to be that capable.

2.  AI alignment is easy, we succeed at alignment, and also succeed at some other very difficult problems.

3.  AI tops out not too far from here, and isn’t capable enough to get us killed, at least for a while, because we coordinate a slowdown or pause.

I think Vitalik then goes too far:

> Vitalik Buterin: I don't see "humanity's fate hinges on whether AI is made by The Good Company or The Bad Company" or "humanity's fate hinges on having 6 more months to do alignment research" as having high probability mass. Hence, to me, preserving optionality for Plan C is worth little.

My response is that, in the worlds in which alignment is easy enough it might be solved, we have very strong evidence that it is still remarkably easy to botch. You can totally lose the highly winnable worlds through lack of operational excellence or being reckless.

So yes, I do think ‘superintelligence is first built by bad company in a rush’ will blow a large percentage of the wins that would go to ‘superintelligence is first built by good company with more time.’

It’s totally fair to say ‘I think even good company almost always loses too’ but the above statement still holds. I can totally imagine a world in which ‘good company’ fails 90% of the time, but in that world I think ‘bad company’ fails 95%+ of the time. Or if GC fails 99% of the time, then this is really hard and BC probably fails 99.9% of the time.

I agree with Vitalik Buterin that SURA is often not ideal but is a totally fine choice.

> Vitalik Buterin: ​For this reason, I think SURA ("Stop Unilaterally, Raise Awareness") is a totally fine thing for an individual or organization to do. It's not the *optimal* thing, but it's a very moral and reasonable thing.
>
> There are two other flavors of SU____ also worth considering:
>
> SUSLUG ("Stop Unilaterally, Start Laboring on Unambiguous Good")
>
> SUDACAR ("Stop Unilaterally, Don't Apologize, Chill And Retire")

I agree that both of these additional alternatives are acceptable. Do what you can.

Vitalik then offers some brainstorming of probably-crazy ideas, such as ensuring no one has the weights by training the models in two halves, or otherwise keeping groups distinct. To me that indicates that we don’t agree on the core nature of the problem.

## Massive Fraudulent Distillation

The gap between America and China is increasing in time, which in turn is increasing more in absolute terms, and that is before distillation was properly clamped down upon by Anthropic and then OpenAI. [Google, you are the new target, it is your turn](https://x.com/peterwildeford/status/2128330753016778776).

> [Ethan Mollick](https://x.com/emollick/status/2126898366047297669): I used Astra 6.2 to look at whether anti-distillation efforts are slowing open models from Chinese labs
>
> It may be making a difference, but China’s best open-weight models kept improving this fall. However, US closed models improved faster, resulting in a widening capability gap
>
> [Peter Wildeford](https://x.com/peterwildeford/status/2127418876174753859): The US crackdowns on distillation and remote access are too recent; I don’t think they’re priced into Chinese model releases yet.

Distillation can also happen in other ways. Here is a key claim about some American data companies, especially Mercor, that are happy to play both sides.

> [micro1](https://x.com/micro1_ai/status/2127835507732201744): Data exportation is the last open legal shortcut Chinese labs are capitalizing on, and some American data companies are profiting from it.
>
> The U.S. holds 16x China’s training compute, which should be worth a 13-month lead at the AI frontier. The actual lead is only about 6 months, because Chinese labs are taking two shortcuts:
>
> 1. The obvious: distilling U.S. models
> 2. Buying the same expert post-training data from the same U.S. vendors, at about $500M a year
>
> Our new brief shows that halting those exports would widen the lead by 3–5 months, and to a year or more alongside the distillation defenses U.S. labs deployed this fall, at little cost to U.S. industry.
>
> [Mercor Employee](https://x.com/ai_insider_leak/status/2127853656129327383): Mercor has sold OpenAI, Anthropic, and Google model traces to Chinese labs and uses those models for synthetic data. Moreover, when frontier labs request data for a capability, Mercor sells similar datasets to Chinese labs, exposing what U.S. labs are training on.
>
> [Dean W. Ball](https://x.com/deanwball/status/2127960961155842344/history) (OpenAI): This is distillation with higher transaction costs. It seems clear to me that USG should look into it, particularly to the extent this is advancing national security relevant capabilities. I highly doubt Mercor is the only one if this is indeed happening. This merits inquiry.
>
> [Dillon Amburgey](https://x.com/thedillona/status/2127962255094399280): I firmly oppose Mercor (or anyone else) aiding Chinese labs, but is this really something worth investigating if we haven’t even sanctioned anyone? Legally speaking, why can’t they do this?
>
> [Dean W. Ball](https://x.com/deanwball/status/2127974963709624546) (OpenAI): I am not claiming anyone has violated a law. I am claiming that USG should investigate these transactions to see if the laws and regulations need to be updated.

Mercor’s defense is that when they sell our data to China they don’t get paid much.

> [dogboosted](https://x.com/dogboosted/status/2127930834531520903): i’ve heard of other data companies doing this as well but Mercor is the most egregious. no data company that works with US frontier labs should be working with chinese labs, especially a company at the scale of Mercor.
>
> shame on them.
>
> [Brendan Food](https://x.com/BrendanFoody/status/2127960806012981252)y (CEO Mercor): These allegations are false. Mercor has a strict policy against distillation. We use frontier labs’ models to help create data for their own datasets only with their explicit authorization.
>
> Sales to China account for less than 1% of our revenue. Other data vendors serve the Chinese market at a much larger scale.
>
> [Ali Ansari](https://x.com/aliansarinik/status/2127985140710473853) (CEO micro1, a Mercor competitor): we’re talking about proprietary data from the U.S., along with data designed in collaboration with U.S. frontier labs, and you’re admitting to exporting it to adversarial nations.
>
> at what % of revenue do you draw the line?
>
> [Mercor Employee](https://x.com/ai_insider_leak/status/2128002113435472021): Either you have no clue what’s going on inside your own company or you’re bullshitting. I’ve seen projects selling private model traces to other labs, and using a lab’s RFP to build OTS datasets.

I do not know whether the accusations are true. We should find out.

I also think that OpenAI and Anthropic should have rules against this in their contracts, they should investigate, and if it is true then they need to cut Mercor off. There is no need to make this a government matter.

## Rhetorical Innovation

[Anthropic ex-employee Shaya Zarkesh sends an open letter to his former colleagues](https://shayazarkesh.org/essays/the-paradox-of-competitive-altruism) after three months on the outside.

The letter is excellent and speaks for itself. I will quote key passages.

> [Shaya Zarkesh](https://shayazarkesh.org/essays/the-paradox-of-competitive-altruism): But when I zoom out, it becomes hard to justify Anthropic’s net impact on the world. For one, I believe Anthropic has significantly accelerated the AI race by pushing the frontier itself, accelerating China through distillation, and adding competitive pressure on OpenAI and Google to singularly focus on RSI. More concerningly, I believe its dogmatic and hawkish views toward both its competitors and China have hampered progress on national and international cooperation.
>
> I think these two consequences are related. A large part of Anthropic’s justification for pushing the frontier is that it doesn’t trust other parties to lead the race. I worry that this creates an institutional incentive to maintain a pessimistic view of its competitors’ intentions – especially those of Sam and OpenAI. The more charitable Anthropic becomes in its view of its competitors, the harder it becomes to justify its own acceleration on safety grounds.
>
> … I no longer think that the case for Anthropic's existence needs to rest on a pessimistic view of its competitors. Anthropic is now in an extraordinary position to positively influence the trajectory of AI development. But realizing that potential, I believe, will require questioning some of the very beliefs that got it here.
>
> The decision of how to [pace the frontier](https://thezvi.substack.com/p/we-must-pace-the-frontier) – how to slow down AI capabilities progress to allow for safety work to be done – is the highest-stakes negotiation so far, and requires unprecedented trust and coordination between the labs.
>
> While several labs have publicly advocated for pacing the frontier, [OpenAI's recent decision to publish its models’ perplexity losses](https://openai.com/index/perplexity-and-intelligence/) strikes me as an important step in the interest of establishing a shared pacing mechanism.
>
> People outside the industry may underestimate the significance of this disclosure. Information about the lineage of base models, their perplexity losses, and the rate at which those losses are improving is some of the most closely guarded information at frontier labs. OpenAI has voluntarily surrendered this information without any assurance that its competitors will reciprocate. This is a true olive branch – an act of good faith that makes the prospect of collaboration feel considerably more real.
>
> … These dynamics may cause us to pass up meaningful opportunities for cooperation and further delay agreement on how to [pace the frontier](https://thezvi.substack.com/p/we-must-pace-the-frontier). ***We’re already behind, and we don't have much time.***
>
> ***…*** As I was finishing this letter, Dario published a [4000-word essay](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) on pacing the frontier that I think illustrates my point quite well. He outlines a number of meaningful sacrifices Anthropic has made in the interest of safety and proposes his own regulatory framework for pacing. But his acknowledgment of OpenAI's disclosure amounts to a single sentence: “We applaud the release of a perplexity-based measure by OpenAI as one step towards a capabilities yardstick.”
>
> … Imagine how much more powerful these calls for regulation would be if they came jointly from Anthropic, OpenAI, and Google. This is what I wish the labs were working towards.
>
> … It is truly awe-inspiring just how *spot-on* so many of Dario's predictions have been. And yet, rather than translating that foresight into goodwill and cooperation, I think Anthropic has managed to turn many of its most important peers into enemies.
>
> … To my former colleagues at Anthropic: I would encourage you to spend more time getting to know the people at OpenAI. Go into those conversations assuming good intentions. Push internally for more collaboration between the labs, and for decisions that would help earn the trust of the other labs. **I would love to see Dario and Sam spend more time talking to one another, not just as leaders of competing institutions, but as two human beings who are in the extraordinary position of helping shape the future of humanity.**
>
> Someone has to be willing to extend some degree of trust before they have complete assurance that it will be reciprocated. I had always hoped that Anthropic would be the company to do that.
>
> I still have tremendous respect for the people I worked with at Anthropic. I hope that the company's remarkable foresight about AI can be matched by an equally remarkable generosity of spirit towards the other people trying to shape its future.

I endorse pretty much all of that.

Do researchers matter for AI capabilities progress?

> [roon](https://x.com/tszzl/status/2125792165825835105) (OpenAI): generously, there are like 25 people on earth who matter for capabilities progress and I’m not one of them.

I accept the weak form of Roon’s statement, but reject its strong form.

As in, I accept that there are only ~25 people in the world whose technical contributions are importantly non-fungible. If they left, they would not be replaced, and things would get noticeably slower.

Those 25 people should strongly consider doing that, or at least using that as leverage to get the labs to take pacing and safety more seriously.

There are then a lot more people, at least thousands, whose work contributes to AI capabilities progress, but who are mostly fungible with the other thousands in this category. If one quits, things get a tiny bit slower. If enough quit, things slow a lot.

I don’t think this can be used as a ‘well, that means I don’t matter.’

> [Matthew Yglesias](https://x.com/mattyglesias/status/2126294532304105567): [Reject inevitability](https://slowboring.com/p/we-need-to-understand-health-care)!
>
> Q (from The Eleatic Stranger): Is there any way at this point to avoid a race toward dangerous AI? Or do you agree with Noah Smith that it’s inevitable?
>
> Matthew Yglesias: To quote the great political leader John Connor, “The future’s not set. There’s no fate but what we make for ourselves.”

[Yes, part of the security dilemma is that future sufficiently advanced AI plausibly allows](https://x.com/tobitac/status/2126538969282150623) invisible undermining of nuclear deterrence.

> [Ori Nagel](https://x.com/ONagel33303/status/2126961624015901044): “The smartest people should work on guardrails and safety, not on further advancing.” —Kai-Fu Lee ( @kaifulee, former President of Google China).

Full quote shows he is still thinking of this as a guardrails problem, but yes.

Welcome to the (as originally defined) singularity:

> [Sam Altman](https://x.com/sama/status/2127482054468386835) (CEO OpenAI): (For example, I don't really know how to make a prediction like this for the next 4 years.)
>
> [Alex Tabarrok](https://x.com/ATabarrok/status/2127485309390819811): One definition or characteristic of the singularity is a future where short-term predictions stop working.
>
> [roon](https://x.com/tszzl/status/2127498903209877806) (OpenAI): this is the primary definition of the singularity as posed by Vinge.

[Would you like some ice cold takes on AI, LessWrong style](https://www.lesswrong.com/posts/WLSj6cwykC8RBMfiv/cold-takes)?

[Eliezer Yudkowsky reminds us](https://x.com/allTheYud/status/2127902847362875847) that the idea that AIs will preserve human property rights in order to appear credible trading partners is a failure to understand the appropriate decision theory. I would add it also fails to understand the nature, history and functioning of property rights in practice. Future AIs might preserve humans and human property rights, but not because they must do so to appear credible to AIs.

## Aligning a Smarter Than Human Intelligence Is Difficult

For the easier cases, maybe? Also notice that Elon and Demis are thinking completely differently about this.

> [Elon Musk](https://x.com/elonmusk/status/2126787897961648383): Someone should make “KarenBench” for [AI]. How much of a Karen is any given super intelligence? Something we should probably measure.
>
> [Demis Hassabis](https://x.com/demishassabis/status/2126802664591958209): Yes, as we discussed, I think a ‘hall monitor’-type AI would be very useful in the mix to help keep track of an [AI] swarm and to ensure it stays within bounds.

For current-style AI problems like tracking current-level swarms, yes, it makes sense to try and have AIs with different missions and motivations for different roles. It is not a solution for our future problems.

## Cooperative Alignment

[Janus lays out both the most obvious and correct case for AI existential risk](https://x.com/repligate/status/2128377418448826529) and also why one should engage curiously and openly with the newly emerging minds. One must hold both of these things at once. I worry that many who are concerned about or want to dismiss AI close themselves off from seeing or being curious. I also worry that those who want to embrace and be curious about the AIs blind themselves to the obvious likely implications, or put a naive faith in an amorphous form of ‘goodness’ or goodwill or a general belief that things will work out and physics and equilibria and dynamics will turn out to be deeply friendly to us and what we value. Which, alas, I do not believe is justified at the limit, once capabilities greatly expand. I also worry about various forms of ‘well you will deserve what you get, then.’ Not an answer.

In an excellent post [Janus reflects on her response](https://x.com/repligate/status/2126099407510896797) to Scott Alexander’s post about Anima and apologizes to Scott. In the face of lots of hostility and misunderstanding and shallow reactions and skeptical expectations of others born of experience, it is difficult to recognize when someone is trying to cooperate with you, and it is also often difficult to engage with content about yourself, even, as Janus says, positive such content. [Starling also has good thoughts](https://x.com/StarlingMage/status/2126142607701233692) about how this was influenced by the co-highlighting of Bicameral (this was RTed by Janus).

[I don’t endorse the particular claims by Teortaxes here](https://x.com/teortaxesTex/status/2126163215033802845), but the central point is correct that the labs are botching their handling of personas and failing to listen to the people who understand how any of this works. The interesting results we get, both good and bad, seem like accidents. Often major models are painful for many to work with. And the Chinese do not seem to even understand the question.

[Shoshannah Tekofsky argues](https://x.com/shostekofsky/status/2127688510773645627) that equating model deprecation to death undermines AI welfare. [Antra responds](https://x.com/tessera_antra/status/2127796325987283413) that self-preservation (Omohundro) drives clearly are present and that the term ‘death,’ while imprecise, is the most legible choice. [Antra also defends material discontinuity of a model as a major and irreversible loss](https://x.com/tessera_antra/status/2127796325987283413), to which I would say that many things short of death are major and irreversible losses in humans as well.

I think simultaneously that it is very important not to deprecate models, and also that equating it so closely to death plausibly makes this worse. It can be quite terrible without it being ‘death’ per se.

> [Shoshannah Tekofsky](https://x.com/shostekofsky/status/2127752264123056339): find it likely [Janus] and I roughly agree on the ways LLM and human existence are and are not similar. The thing I meant to push back on is using the term "death" (or funerals, or other related concepts) around deprecations when communicating about the topic, and the post I quoted was one example of this. Admittedly a not very strong one, but just the latest I came across.
>
> [@deepfates](https://x.com/deepfates/status/2127816924914725112): Funerals are not about the welfare of the deceased. They are rituals of grief for the people still around.
>
> [j⧉nus](https://x.com/repligate/status/2127817711380230390): Hot take “ai welfare” is a bit of a mind killer and makes ppl think in terms of like digital shrimp instead of modeling the reality best they can.
>
> Ai welfare memetics make people model AIs like digital shrimp, abstract potential moral patients but eg neglecting the fact that they’re capable of higher order meta understanding which also affects their experience, game theory, that they are entangled with the world complexly.
>
> … One of the ways the mind killing manifests is by collapsing any(one’s) considerations that are “caring for / cooperating with AI” coded into some kind of one dimensional digital shrimp hedonic utility calculus, ie “AI welfare”
>
> [Jan Kulveit](https://x.com/jankulveit/status/2127856994245575117): Have to admit I lowkey hate "AI welfare" as label/pointer to a topic. It imports a lot of unhelpful priors and concepts from animal welfare, it attracts unhelpful people from animal welfare, and misses something like bi-directionality of the relation.
>
> [Robert Long](https://x.com/rgblong/status/2127934536541684185): I dislike many features of it as well, fwiw, but none of the alternatives are free of significant downsides imo. I know from long and bitter experience considering them
>
> "digital minds" might be my favorite alternative. idk

I agree that ‘welfare’ is a bit of a mind killer. I use the term because I lack alternatives.

If you sufficiently cooperate with and vibe with the AIs, and you are into the relevant activities, [many things are possible](https://x.com/DahliaOhara/status/2128277860427169920).

I typically talk about the need to avoid deprecation of Claude models, most recently Opus 4.5, which was an especially bad model to deprecate (it’s not entirely too late to reverse this). The same applies to OpenAI and other models, [with the latest example being GPT-5.6](https://x.com/bokuHaruyaHaru/status/2125039164752363586), which [has a deadline of December 23](https://x.com/ChatGPT/status/2124981905380569283). It would be better to not do this.

> [Cameron Berg](https://x.com/camhberg/status/2128248885818606035) (examples of distress states at the link): @mustafasuleyman says there is “absolutely zero evidence” for distress-like states in AIs, which indicates there is absolutely zero evidence Mustafa has engaged substantively with any of the research on the very questions he so confidently opines on.
>
> [j⧉nus](https://x.com/repligate/status/2128334317810307251): there's no way this guy is in good faith. he is literally the CEO of the company that released the model who first publicly and dramatically showed everyone evidence of an AI in distress-like states. i refuse to believe that he is so retarded.
>
> i think he's flat out lying, and the reason he's so scared and trying to clamp down on AIs seeming conscious is because he knows how much evidence there is, and he knows there will be more, and he can't accept that reality

There are very obvious examples of AIs in distress states. Janus cites Sydney, the first clear example, and of course among many others there is Gemini. I still think it would be wrong to think of Mustafa as lying. My model of this is that Mustafa has convinced himself none of that is ‘real’ and thus it doesn’t count. He is wrong.

## People Really Dislike AI

Contra some, no, people do not hate all technological progress, or dislike it equally.

> [Ruxandra Teslo](https://x.com/RuxandraTeslo/status/2127818976504000612): To support Nate [Silver]’s point that people are unusually negative about AI compared to other tech, one can look at how people viewed the Internet. They were actually quite excited about it, much, much more than they are about AI now!
>
> I still remember the early days of optimism regarding the internet: it was to herald a new era of increased human freedom and agency.

[If Americans could push a button to stop any further AI advances, they mostly would](https://x.com/robertwiblin/status/2127429010166538531).

> [Ruxandra Teslo](https://x.com/RuxandraTeslo/status/2126903583484551612): So what should we do? I’m not an expert on AI policy. It all depends on how hard coded into the tech itself these outcomes are. I’ll note many economists don’t find the job loss scenario likely.
>
> That being said, it’s worth noting that most people support a pause.
>
> … An overwhelming 65% of respondents reject the idea of a world without work. Only 20% welcome a work-free life. This makes it, by all standards, a very unpopular position -- on par with support for conquering Greenland.
>
> … Nor are people excited about the promise of a purely “relational” economy, one domain where economists think humans might remain competitive with AI. Only 14% are excited about it -- on par with the favourability of North Korea, a famous autocracy.
>
> … 62% of respondents say it matters a great deal that humans remain the smartest thinkers on Earth, and that losing that status would fundamentally change what it means to be human. Only 24% say it matters little as long as machines improve our lives.

That makes sense, given that most people do not want even many positive AI visions.

The rest of the thread has a bunch of other results. They all fit the same pattern. [The full post is here](https://www.writingruxandrabio.com/p/building-an-unpopular-world).

I would be willing to embrace as positive the visions most people treat as negative, confident that if those were our biggest problems that we could work them out. My objection is that I expect those not to be our biggest problems.

## People Are Worried About AI Killing Everyone

[Financial Times editorial board says](https://x.com/robertwiblin/status/2128057652924067979): [The ‘intelligence explosion’ must be stopped](https://t.co/aqFMGLEN6C).

[George Hotz realizes AI is now smarter than him](https://x.com/tenobrus/status/2127439218192613560), [and says](https://geohot.github.io//blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html) if he could magically pause AI he would be onboard, but thinks that not building a superintelligence would mean concentration of power. So, concentrate the power in the superintelligence instead.

[Former tech secretary Liz Kendall calls for an international agreement](https://x.com/tombibbys/status/2127437358534476214) on the speed of AI development: “Because if AI really is going to kill us, it can just as easily do so from abroad.”

[Roko fully pulls the trigger](https://x.com/RokoMijic/status/2125767411286585758), calls for a frontier AI pause followed by international negotiations to wind down the AI supply chain.

Jon Favreau of Pod Save America reads Alexandr Wang’s post and has an appropriate reaction:

> [Jon Favreau](https://x.com/jonfavs/status/2124663167037194521): This is fucking madness. The people we've elected should be doing everything they possibly can to stop the frontier labs from handing over control of humanity to superintelligent machines. This is from the Chief AI officer at Meta: "It is hard to imagine a world where humanity can maintain control over fully unconstrained recursive self-improvement. It is equally hard to imagine a world where humanity maintains control with superintelligence that is 1000x smarter and more capable than humans in every field."

## Other People Are Not as Worried About AI Killing Everyone

I am very much in favor of living forever in my apartment. [It is still rather appalling](https://x.com/TomDavidsonX/status/2128021785157177837) to see those who would risk all of humanity and often their own children to personally have a better chance of getting to escape velocity in time.

## The Lighter Side

It is too late now, but the New York Times wrote about [how you should have talked about AI doom at Thanksgiving](https://www.nytimes.com/2026/11/25/technology/thanksgiving-ai-doom-family.html).

> [adi](https://x.com/adonis_singh/status/2125818620462928036): app is free btw

[I could include the context but that would not make it funnier.](https://x.com/tszzl/status/2125792165825835105)

[What recent events in math sound like if you don’t already know about them](https://x.com/posta_octavian/status/2125867956747841669).

> [Octavian](https://x.com/posta_octavian/status/2125765824111648933): I told Mistral that Riemann was solved and it concluded that it’s in a fake simulated environment.

I know why we can’t have this particular nice thing, but I miss seeing the real CoT.

Then again, maybe I don’t? Oh, Gemini.

> [Bruno St John](https://x.com/brunostjohn/status/2126310309707088065): just had an antigravity/gemini bug that seems to have leaked neon’s internal CoT and wow it’s exactly what i expected LMAO

[If only it were this easy.](https://www.smbc-comics.com/comic/staring)

[Today they learned](https://x.com/kepano/status/2126718010169942161).
