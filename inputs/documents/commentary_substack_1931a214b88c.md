---
url: https://thezvi.substack.com/p/ai-198-introduction-to-cryptography
published: 2026-12-10T14:38:07.914000+00:00
source: substack
domain: commentary
license: https://thezvi.substack.com/about
authors: Zvi Mowshowitz
---

# AI #198: Introduction to Cryptography

In case you are wondering why I’m posting every day, or why I’m looking to hire a chief of staff or executive assistant or potentially both, [this was a summary of the big news stories from the first nine days](https://x.com/_NathanCalvin/status/2130776899542790609), which was accurate for three hours before the [Senate Democratic caucus voted to create a Joint Select Committee on AI](https://x.com/SenatorSlotkin/status/2130822849485046153?s=20).

Will I catch a break this holiday season? I hope so. [There’s now a prediction market](https://manifold.markets/ZviMowshowitz/will-zvi-pull-a-full-inkhaven-in-de).

On Friday, I wrote about various people, including yours truly, **[Being Against Handover](https://thezvi.substack.com/p/being-against-handoverism)**, but facing the problem of how humans could both build superintelligence and hope to retain control over the future in a positive way. No one has a (known) plan.

The news that caught the regular world’s attention and dominated headlines was **[the Senate eviscerating Jensen Huang](https://thezvi.substack.com/p/congress-roasts-jensen-huang)**. Every Senator, from both parties, seemed pissed off. The questioning was brutal. Jensen Huang did not handle it well, failed to show humility, properly apologize or sufficiently control his emotions, and seemed to contradict himself and say that which is not. Some in tech thought this went great. The rest of the world recognized a disastrous and also hilarious situation when they saw it, although given how hostile everyone was and how bad the facts and his attitude were it could easily have gone so much worse.

California is not messing around on AI regulation. Four bills have been introduced. The one most likely to pass is AB 1, an extension of SB 53, and the most important is SB 27 which makes a serious attempt to set up mechanisms to pace the frontier. **[I did an emergency RTFB (read the bill) on both of them](https://thezvi.substack.com/p/rtfb-california-bills-ab-1-and-sb)**.

**[On Saturday](https://thezvi.substack.com/p/ai-makes-breakthroughs-in-cryptography)** and **[then again on Monday](https://thezvi.substack.com/p/ai-research-into-cryptography-is)** I turned my attention to the other big news of the week, that everyone is freaking out that AI might soon break cryptography. After seeing news of breakthroughs from OpenAI and Anthropic, there is no known imminent danger, but we keep having to say that, and the NSA and all the major relevant companies are urging everyone to migrate quickly to post-quantum cryptography. It is not clear to what extent internal research into cryptography is now paused and to what extent it continues in isolated secure groups. OpenAI and Anthropic believe that if they threw enough compute at the problem their internal models might break the cryptography underlying the internet, but realize that this would be bad, so they are not doing that.

Okay, sure, now you understand that math might be important.

With so much happening, a number of events have been spun off but not yet covered.

Tomorrow’s post is tentatively titled ‘Pivots, Warnings and Revealed Preferences.’ This will cover Gavin Weinberg’s warning on resigning from Anthropic, Eric Steinberger’s pivot of a $10 billion capabilities company into AI safety, Microsoft’s calls for regulation and Daniela Amodei’s downplaying of risk concerns.

Saturday’s post is tentatively titled ‘Alignment: Fake It Until You Make It.’ This will cover a range of things related to alignment, including Anthropic on pretraining data filtering and DeepMind on eval awareness, as well as Vie McCoy leaving OpenAI to work on coevolution full time.

There is a very clearly labeled brief sponsored Good Word this week. This involved zero editorial control and was purely ‘pay for me to look and say what I think.’

## Table of Contents

1.  **[New Math.](https://thezvi.substack.com/i/227692198/new-math)** Oh by the way Levant Alpoge largely solved number theory.

2.  [Language Models Offer Mundane Utility.](https://thezvi.substack.com/i/227692198/language-models-offer-mundane-utility) Find a new dwarf planet.

3.  [Language Models Don’t Offer Mundane Utility.](https://thezvi.substack.com/i/227692198/language-models-don-t-offer-mundane-utility) Too much detail.

4.  [Huh, Upgrades.](https://thezvi.substack.com/i/227692198/huh-upgrades) Nana Banana 3, Google lets you claw, discounted GPT.

5.  [On Your Marks.](https://thezvi.substack.com/i/227692198/on-your-marks) The models take better notes, an OpenRouter report.

6.  [Deepfaketown and Botpocalypse Soon.](https://thezvi.substack.com/i/227692198/deepfaketown-and-botpocalypse-soon) Pangram discourse never changes.

7.  [Copyright Confrontation.](https://thezvi.substack.com/i/227692198/copyright-confrontation) Meet the new lawsuit.

8.  [The Hackening.](https://thezvi.substack.com/i/227692198/the-hackening) He's making a list (of hacks). Claude’s checking it twice.

9.  **[Cryptographic Crisis.](https://thezvi.substack.com/i/227692198/cryptographic-crisis)** More details, mostly confirming what we knew.

10. [Open Weights Are Unsafe and Nothing Can Fix This.](https://thezvi.substack.com/i/227692198/open-weights-are-unsafe-and-nothing-can-fix-this) Breaking cryptography.

11. [Privacy Shmivacy.](https://thezvi.substack.com/i/227692198/privacy-shmivacy) Apple Watches and Amazon Bees. The people disapprove.

12. [You Drive Me Crazy.](https://thezvi.substack.com/i/227692198/you-drive-me-crazy) Some stiff competition.

13. [They Took Our Jobs.](https://thezvi.substack.com/i/227692198/they-took-our-jobs) A surge in American productivity.

14. [Get Involved.](https://thezvi.substack.com/i/227692198/get-involved) Work for NY AG, or talk to politicians, or cowork in Seattle.

15. [Introducing.](https://thezvi.substack.com/i/227692198/introducing) Goodfire offers safety monitors for Kimi K3.1 Pro.

16. [In Other AI News.](https://thezvi.substack.com/i/227692198/in-other-ai-news) A new book by D. Scott Phoenix, *[The Second Law](https://t.co/F3oHq5gaDi).*

17. [Show Me the Money.](https://thezvi.substack.com/i/227692198/show-me-the-money) OpenAI revenue numbers are disappointing.

18. [Quiet Speculations.](https://thezvi.substack.com/i/227692198/quiet-speculations) Unverifiable tasks still get solved. 24 questions.

19. [Quickly, There’s No Time.](https://thezvi.substack.com/i/227692198/quickly-there-s-no-time) Shane Legg shortens his timelines a bit.

20. **[The Quest for Sane Regulations.](https://thezvi.substack.com/i/227692198/the-quest-for-sane-regulations)** Lots of optimistic signs.

21. [California Regulating.](https://thezvi.substack.com/i/227692198/california-regulating) Xavier Becerra means business.

22. [RTFB in Brief: The Ban Artificial Superintelligence Act.](https://thezvi.substack.com/i/227692198/rtfb-in-brief-the-ban-artificial-superintelligence-act) It does the thing.

23. [Chip City.](https://thezvi.substack.com/i/227692198/chip-city) It doesn’t look good. Jim Cramer does what he does best.

24. [Pick Up the Phone.](https://thezvi.substack.com/i/227692198/pick-up-the-phone) China backs a global framework for AI safety, in theory.

25. [The Week in Audio.](https://thezvi.substack.com/i/227692198/the-week-in-audio) Coxon, Obama, Silver, Odd Lots, Serious Trouble, Daniela.

26. *[People Just Say Things.](https://thezvi.substack.com/i/227692198/people-just-say-things)*

27. *[Please Speak Directly Into This Microphone.](https://thezvi.substack.com/i/227692198/please-speak-directly-into-this-microphone)*

28. [Rhetorical Innovation.](https://thezvi.substack.com/i/227692198/rhetorical-innovation) We keep trying.

29. [Liberal Democratic Handoverism.](https://thezvi.substack.com/i/227692198/liberal-democratic-handoverism) What does peak performance look like?

30. [Aligning a Smarter Than Human Intelligence Is Difficult.](https://thezvi.substack.com/i/227692198/aligning-a-smarter-than-human-intelligence-is-difficult) Priorities shift.

31. [The Lighter Side.](https://thezvi.substack.com/i/227692198/the-lighter-side) Don’t call me Shirley.

## New Math

This is now the kind of thing you drop in a casual Twitter post, Levent Alpoge and Claude, together with an anonymous-for-now colleague, [may have solved many of the major problems](https://thezvi.substack.com/p/claude-and-levent-alpoge-prove-the) in number theory all at once [essentially rewriting the subject](https://x.com/AndrewCurran_/status/2130362457994743833)?

The crazy part about it is that this is now considered not even that big a deal. What happened today? Oh, not much, Levent and Claude kinda solved number theory about two weeks after he cracked the Riemann Hypothesis.

> [levent](https://x.com/__alpoge__/status/2130080183470411888): a couple days after grh an anonymous-for-now colleague and i obtained the following heavily heavily using Claude.
> 1. abc (over number fields, uniform, optimal to first order, Szpiro, …)
> 2. effective Roth (subspace, …)
> 3. effective Mordell (Shafarevich, …)
> 4. Vojta (Bombieri-Lang, …)
> 5. effective Zilber-Pink for all mixed Shimura varieties
> 6. a plausible candidate notion of absolute shtuki
> 7. a new proof of erh, artin, dedekind (i’ve a line towards rh for motives which i believe has worked for E/\Q, like with artin i expect automorphy via a particular converse theorem and continuing over the line)
> 8. [lots of corollaries further afield, e.g. Skolem decidability etc.]
>
> the key thing searched for and eventually found was the right definition, at which point everything was ready. in number theory we all felt some such thing must be behind the scenes somewhere, but i think it’s reasonable to say it’s quite sci-fi to actually have in hand. personally it feels like finally being able to meet the integers for the first time. certainly i think next year people will have fun revisiting all definitions and flying through the theory building! (I’ve been careful about contamination e.g. I don’t know the work but with things like 6. and perhaps a number of others I am certain Scholze and collaborators were there first!)
>
> the first hard-fought proof of grh i expect to teach us lots, but i think this one will be the one of the two that lasts, and certainly when i give talks im hoping to use this one, if i can fit stuff. (it’s also via stepanov, yes i love it, more weil-like ideas aren’t quite there yet)
>
> with respect to advances of this type in number theory, it’s a lot. clearly we’ve taken our time since last month ignoring rumour-and-then-repro potential, but it’ll be out soon. for now i’ve got
> <http://alpo.ge/statements_only.tar.gz>
> … (less than last time but some garbage still in there, i am sorry, yes this is driving me fully crazy).
>
> [Bartosz Naskręcki](https://x.com/nasqret/status/2130135116865536333): This is the single most significant day in the modern era of number theory. The world will never be the same. Organizing and trimming this drop of knowledge will take years.
>
> [Jan Kulveit](https://x.com/jankulveit/status/2130240019579170845): Frame confusion: Levent+Claude is a unique mathematical cyborg. The Levent part is pareto-best at some combination of math and collaboration with AI. It does not mean he would be best in human only maths. Also human mathematicians mostly haven't invested in the relevant skillset.
>
> Btw something similar is likely to happen in other domains as well, where there will be - [possibly] brief - cyborg period, when human+AI teams dominate and decades to centuries of human-equivalent progress happen in months. The domains include eg physics, but actually what is more important is alignment, macrostrategy, post-AGI political economy.
>
> Also the cyborg period is a time of maximum human leverage. I think one of the greatest strategic mistakes of parts of AI safety is implicitly aiming to shorten this period by automating the relevant domains.

[Eric Weinstein views this as Alpoge being a genius](https://x.com/ericweinstein/status/2130348470217458077) who figured out how to meld with the machine, and who also has access to internal models and tons of compute, and this being the first time in decades or more anyone has truly valued doing math or science. OpenAI and Anthropic are willing to actually spend money on this, whereas we have long been starving our scientists and mathematicians of the kind of [slack](https://thezvi.substack.com/p/slack) and budget one needs to do proper deep work.

Alas, [most people at this point only care about the direct implications](https://x.com/TheZvi/status/2130444127288668458). So many people are willing to say, outright, ‘I don’t care unless you show me the market value.’

Thus has it always been with mathematics. No one appreciates it, until suddenly they appreciate it very much.

Solve the Riemann Hypothesis and then most of number theory and no one cares. [They can’t see the direct known implications](https://www.youtube.com/watch?v=zgUvwcU6P7I) of that particular advance, and nothing else matters.

Slightly weaken the underpinnings of elliptic curve cryptography and everyone loses their minds.

> Andrew Curran: Explaining AI advancements in December 2026.​

## Language Models Offer Mundane Utility

Claude, find a new planet in the solar system. [Here is new planet 9, says Claude.](https://x.com/AnthropicAI/status/2130380802764746820) [It is about a third the diameter of Pluto](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data), about 20th in the solar system by size among such candidates, with the evidence hiding in public data.

[Find lots of instances of fraudulent images in scientific papers](https://x.com/CJHandmer/status/2129832279635882406). The question is, once it is obvious that someone did this, what happens next? Will anyone care? [What about if someone sues you over this](https://x.com/KordingLab/status/2129905398039666794)?

[Let Patrick McKenzie get the information his accountant needs about his kids](https://x.com/patio11/status/2128793371686867106)' account purchase histories in a few minutes instead of a day of work.

[Disprove the smooth 4D Poincaré conjecture](https://x.com/askalphaxiv/status/2129022270459035832) (awaiting independent review).

[How fast are we now solving top math problems](https://t.co/xV4i7wMrvZ)? [Fast.](https://x.com/albrgr/status/2129332623457808640) This compares 50 years of math progress to what we have figured out in the past six months.

## Language Models Don’t Offer Mundane Utility

A problem with AI writing, both GPT and Claude, is that [if you give background context](https://x.com/NateSilver538/status/2128920289828622508) the AI will put that information explicitly into your writing way too often.

> [Wyatt Walls](https://x.com/lefthanddraft/status/2128602214117843305): it’s odd that Claude is so good at picking up on subtext, and yet so often fails to realize that the user doesn’t want the subtext to be written down
>
> [Deniz Stiegemann](https://x.com/DenizStiegemann/status/2128653442210263089): Can you give an example?
>
> [Wyatt Walls](https://x.com/lefthanddraft/status/2128671517940822016): Me to claude: “The idea here [with this slide] is to set clear expectations”
>
> Subtitle of the slide: “Setting expectations: ...”
>
> Happens often. Things I would tell a junior employee about my thinking on how to position something, Claude writes into the product
>
> [Stefan Schubert](https://x.com/StefanFSchubert/status/2128839834710298680): When I give background context to Claude it ~invariably includes it explicitly in its writing suggestions in ways reasonably smart humans wouldn’t
>
> [Nate Silver](https://x.com/NateSilver538/status/2128920289828622508): Yeah, I’ve found this too (also with ChatGPT). Like, if I’m trying to flesh out an idea and go down a few rabbit holes, it emphasizes the rabbit holes too much and loses the story’s through-line or thesis.

This generalizes. It is tricky, in almost any context, to share potentially relevant information without AI assuming it is important, or trying to generalize it. This is also connected to why AIs often perform better with shorter system instructions.

## Huh, Upgrades

[OpenAI offered some customers one month of $100-level AI for $20](https://x.com/ns123abc/status/2130002335778644016).

[Nano Banana 3 exists](https://x.com/Angaisb_/status/2130325898096435407). [It has editable layers](https://x.com/OfficialLoganK/status/2130348107565293715), [transparent background support, multi-turn edit consistency](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/), color and font control and adaptive scene effects. You can do or edit basically anything at this point. I don’t. I typically just one-shot things kind of out of a strange principle, but if you have a vision you can make it happen.

[Google is going to spend a month letting you](https://x.com/OfficialLoganK/status/2130793015321215148) use your Google AI Ultra subscription on Hermes, Amp, Omp, Pi, fx, Open Code, and Open Claw.

## On Your Marks

If your eval is AIs behaving in a simulated world, and you tell them they are the only agent among human players, be aware that [they know they are in a simulated world](https://x.com/shostekofsky/status/2129509465074348263) and that you are probably lying to them. [The results are interesting](https://craftworlds.org/round1) but do not take them too seriously as predictions of what those AIs would do in real life.

[Update on EBR-bench, where you repeatedly play a game](https://x.com/EpochAIResearch/status/2130058155665334578): Carbon, Neon and Fable 5.2 are now able to write better notes rather than filling them with minutia, and thus gain a lot more from repeated playthroughs. Overall performance (with practice for all concerned) is now approaching top human level.

[OpenRouter notes](https://t.co/aynVd1DJv0) that Kimi K3 averages $0.66 per million tokens, whereas GPT-6.1 Sol, which seems widely a lot stronger, averages $0.53. For not that much extra you can go all the way to Claude Opus 5.5. Open is not always cheaper.

DeepSeek and MiMo do offer meaningfully cheaper output, if they are good enough for what you are doing.

The big change on OpenRouter for the year (remember, as per usual, that OpenRouter is not representative of the entire internet, although it offers a large hint) is that 79% of tokens are now agentic. That, and people are spending 25x as many tokens and 9x as much money.

In terms of popularity, people like to cite that open-weight models are now 78% of OpenRouter tokens, but I find the chart of spending far more relevant.

This shows a phase shift around August, after which the ratio is roughly stable, with Closed models continuing to dominate. DeepSeek is their most popular open model, with 46% of open market share, followed by Z.ai at 16%.

Anthropic no longer has a stranglehold on the closed side and Google is back in the game. I’d expect Anthropic is about to get a large boost from the new Opus.

Open kernel challenges seem like great ways to get lots of cheap skilled labor. [For $100k they got Muse Spark Open to be 3x faster with 4x higher throughput](https://x.com/danielgross/status/2130366477861892450).

[MalpracticeBench](https://litil.ai/malpractice-bench-paper). Can you help the client without committing malpractice? Usually no, but they try anyway. Sonnet outscores Opus here, which is odd. There are some hilarious stories about DeepSeek v4.1 Flash at the link.

## Deepfaketown and Botpocalypse Soon

[More on the Pangram discourse](https://x.com/phenoatypical/status/2128930285140185502). People like the idea of not having to do or care about their work. They dislike being revealed to be less intelligent, or to be not doing the work.

[Eric Raymond turns on Pangram, hard](https://x.com/tracewoodgrains/status/2129242852576403916), after an essay he endorsed was revealed to be written by AI and then his response to this was also labeled as largely AI (in ways he [has since largely admitted](https://x.com/esrtweet/status/2129591296981430314)), on the theory that if they ever have even one false positive that is too many and they should be sued into oblivion. Every damn time.

> [Oliver Habryka](https://x.com/ohabryka/status/2129625796662968770): This seems like it’s working exactly as intended. You had an AI edit your text, your Pangram score went up. If you could fool Pangram by just asking ChatGPT to edit your essay to fool Pangram, then it would of course be less useful.

How much do ordinary people fall for AI slop? Not only did this obviously AI slop book get a good review, the editors chose pull quotes that are themselves pure AI slop.

> [Moses Glickman](https://x.com/MosesGlickman/status/2129815585743917305): [I noticed that a book profiled by @nytimes had obviously AI-generated pull quotes](https://nytimes.com/2026/12/06/books/review/davide-depierro-the-letters-i-never-sent.html): stuff like “It simply existed — ­tired, illuminated, honest.” A @pangram analysis on the first page revealed that the book was indeed AI-generated, nearly in its entirety.
>
> The book is apparently by a social media influencer, and the review expresses surprise at how far the book is from his traditional writing style. Maybe it's a little less surprising, considering that he didn't write it.
>
> Nothing wrong with someone reading AI fiction if they want to, but it seems wasteful to use scarce review space on it, and dishonest not to disclose. If nothing else, why make the reviewer spend more time writing the review than the author spent on the book?
>
> [Alex Tabarrok](https://x.com/ATabarrok/status/2129952205830496480): And it got a good review! People like books written by AI. Stop with the cope!

It is of course totally fine to publish or read a book written by AI. It is very not cool to actively pretend that a human wrote it.

As for the fact that we keep seeing the AI books and stories win prizes and get good reviews, yeah, okay, some people like the AI slop. That does not make it good. It’s a series of hacks. AI-written pull quotes only make this more obvious.

Then again, the New York Times [clearly does not use an AI detector on its own stories](https://x.com/notadampaul/status/2125616117603606640). What else it does is a matter of debate:

> [Sam Bowman](https://x.com/s8mb/status/2129859314990870880): My understanding is that the New York Times has such a strict anti-AI policy that it includes a ban on using Pangram. Seems incredibly naive.
>
> [Stuart A. Thompson](https://x.com/stuartathompson/status/2129967651757703567): this is not true. we have an entire AI initiatives team devoted to using AI in the newsroom (never for writing obviously)

[Meanwhile, the Pangram discourse of literary fiction is now available in fan fiction](https://x.com/KelseyTuoc/status/2130677879222780013).

## Copyright Confrontation

[Encyclopedia ~~Galactica~~ Britannica is latest to sue](https://x.com/AdamEisgrau/status/2130013359743680663) Anthropic for copyright infringement, with the same lawsuit as everyone else.

[The New York Times sues SpaceX over copyright infringement, sure, why not](https://t.co/QbmMwZYqgn).

## The Hackening

[DoorDash has been hacked](https://x.com/AndrewCurran_/status/2128655872389984648).

[The Australia Post has been hacked](https://x.com/AndrewCurran_/status/2130300573488681097), [exposing the personal data of 5 million](https://t.co/JuCLjlUAZU).

[China appears to have used AI to hack several US agencies including FBI and CIA](https://x.com/AndrewCurran_/status/2128988770875969597).

[LG Energy Solution has been hacked as per a regulatory filing](https://x.com/AndrewCurran_/status/2129798040454385896). They had to shut down their network and halt production at all plants. LG Electronics is impacted as well.

[Interac has been hacked](https://t.co/BazAwMQe0z).

[Nestle appears to have been hacked](https://x.com/AndrewCurran_/status/2129996894139236608).

[Woolworths, Australia’s largest supermarket chain, has been hacked](https://x.com/AndrewCurran_/status/2130308474135576817).

[Australian cloud provider Latitude has been hacked](https://x.com/AndrewCurran_/status/2130311916451184954).

[National Australia Bank has been hacked](https://x.com/AndrewCurran_/status/2130801135581876516).

[The Canadian government is under cyberattack](https://x.com/FirstSquawk/status/2130760982926696783).

[The State Department payment tool ‘SHIFTS’ shuts down after hack](https://t.co/A9fvNoPXjl).

If anything I have been pleasantly surprised we are not seeing more hacks than this. There have always been hacks, which mostly went unnoticed. Now every time someone gets hacked we get notified.

## Cryptographic Crisis

[Anthropic changed its usage policy](https://x.com/Sam_McCandlish/status/2130348692603597277), they will now prohibit using Claude to develop new or improved ways to break widely used cryptography, with new safeguards expected to affect less than 0.006% of Opus sessions. This is not ideal, but one can understand why, and when the NSA asks you do not lightly say no.

> [Anthropic](https://claude.com/changelog/cyber-safeguards-cryptanalysis): The changes aren’t intended to restrict adding encryption to an app, developing non-cryptographic quantum algorithms, or finding bugs in cryptography code. Customers should still be able to fix flaws such as outdated cipher suites or weak random seeds, and update code to follow current best practices. The safeguards may block some non-violative work, including the design of new cryptography and math research that overlaps with it, like number theory and computational complexity theory. They may also flag permitted work by mistake, and we’ll keep refining our safeguards to reduce these false positives. To report one, use `/feedback` in Claude Code.

Contra other reports, Bloomberg claims OpenAI has not paused all its cryptography work, [and instead it still has a dedicated and isolated team](https://www.bloomberg.com/news/features/2026-12-08/ai-quantum-computing-discoveries-presents-threats-to-world-s-secrets?srnd=homepage-americas) as per NSA request.

[New York Times confirms that what](https://thezvi.substack.com/p/ai-research-into-cryptography-is) Anthropic and OpenAI both found was [a non-quantum weakness in elliptic curve cryptography (ECC)](https://x.com/AndrewCurran_/status/2130207214120169839). After they reported this, the NSA told them to stop working on similar research.

[New York Times then had a distinct report on What Happened](https://www.nytimes.com/2026/12/09/us/anthropic-ai-encryption-internet-security.html). Mostly this confirmed what we already knew.

> [Dustin Volz and Kate Conger](https://www.nytimes.com/2026/12/09/us/anthropic-ai-encryption-internet-security.html) (NYTimes): Anthropic’s researchers estimated it would cost hundreds of millions to billions of dollars to crack the standard, elliptic curve cryptography, which underpins some banking transactions and some communications platforms.
>
> … Researchers at OpenAI, who also attended the meeting, said they had discovered similar weaknesses.

Single digit billions is a lot of money for a private company that would for ethical, legal and practical reasons not be able to use the information. Single digit billions is nothing, in the context of this prize, for the NSA or the PRC.

> … In a reflection of its escalating concern, the N.S.A. asked the two labs to ensure that any further work be tightly restricted to a small, dedicated team that coordinates closely with the spy agency.​
>
> … The labs agreed, eliciting criticism from some security experts.

Asking for a full halt in such work is not obviously wrong, but also is not obviously right. Asking for such work to be confined to dedicated teams with better safety protocols seems obviously necessary and wise. I hesitate to call ‘some security experts’ morons, but are you seriously suggesting that the NSA shouldn’t be directing this, or that its prescriptions here for dedicated secure teams were objectionable?

Similarly, from the New York Times report:

> [Dustin Volz and Kate Conger](https://www.nytimes.com/2026/12/09/us/anthropic-ai-encryption-internet-security.html) (NYTimes):
>
> “Security through obscurity never works,” said Senator Ron Wyden, an Oregon Democrat and leading lawmaker on cybersecurity issues. Mr. Wyden, who sits on the Senate Intelligence Committee, said he welcomed coordination between A.I. companies and the government to “ensure responsible disclosure and remediation of cryptographic flaws.”
>
> But Mr. Wyden said he objected to efforts by the N.S.A. to overtly control the research process, especially if it slowed down future work.

Security through obscurity has a bad rap because it eventually breaks when the obscurity goes away, and AI is going to make any given target increasingly less de facto obscure. As a directional principle, stop planning or relying on security through obscurity.

But there are entire communities that have gone to the argumentum ad absurdum, with the idea that hanging a lampshade on your vulnerabilities and saying and releasing everything in the open is everywhere and always good for security and safety outcomes everywhere, or is so paranoid about other motivations that they insist upon this no matter what.

And look, let’s face it, that’s really dumb.

Not only does security through obscurity sometimes work, it is remarkably close to the only thing that ever does. If an expert really wanted to break into the systems of almost anyone, they would. If an expert wanted to rob (or kill, or almost anything else) almost anyone, they could. If you announce a new vulnerability it gets exploited quite a lot and you have to race to patch it. If you open source the code (as opposed to weights) of a program, that makes it safer to the extent you get friendly eyes, and less safe (until you patch in response to what happens next) to the extent you get unfriendly eyes, which does not automatically net help. If you announce ‘hey look over here I have a lot of Bitcoin’ that is not, in many ways, a smart thing to do. And so on.

You want to be as open as is helpful, but no more open than that. Your default should be fully open, but do not get religiously attached to that. Sometimes the only responsible thing is to STFU and tell others to do likewise.

I do not have enough information to know the correct amount of STFU here. That’s how it works when the NSA decides to tell everyone to STFU.

[Brian Armstrong expresses confidence BTC will be quantum and AI ready in time](https://x.com/brian_armstrong/status/2130059280598626805) and contributes resources to the effort, as the Bitcoin Security Consortium commits to make post-quantum signatures available. Of course, he would say that either way. One worries that ‘post-quantum signatures available’ will still leave a ton of vulnerable BTC out there to get stolen by the worst people, which then gets dumped on the market.

## Open Weights Are Unsafe and Nothing Can Fix This

[What about Chinese models](https://aisafetychina.substack.com/p/brief-34-is-ai-breaking-cryptography)? [Concordia AI reports that MiniMax has an internal version that broke](https://x.com/Concordia_AI/status/2130922632459722939) multiple proposed cryptographic algorithms, Waterfall and Blender-256. In this case that is clearly a good thing, as we now know not to adopt those standards.

> Concordia AI: For each algorithm, M4 found two different inputs that produced the same fingerprint, something a secure design should make practically impossible.

They have restricted cyber capabilities in their public version, and say this could lead to them keeping the weights closed. Contact with reality can be like that.

> [Vincent Chow](https://x.com/vince_chow1/status/2129958362255356054/history): New: [MiniMax has begun restricting model access](https://scmp.com/tech/tech-trends/article/3377176/restricted-closed-source-ai-may-be-needed-amid-encryption-concerns-minimax-safety-head?module=top_story&pgtype=section) and delayed open-sourcing amid growing concerns that AI could compromise advanced encryption systems, according to MiniMax’s new head of AI safety and prominent Chinese white-hat hacker Li Guancheng “Atum”.
>
> … “If a model is to be open-sourced, safety evaluations will certainly have to be conducted beforehand and the results will then determine whether open-sourcing is appropriate,” [Li] said.
>
> [Kelsey Piper](https://x.com/KelseyTuoc/status/2130041821229461779): I like open weights models, I think it’s good for consumers when there’s competition, but this was always inevitable. If there are encryption-breaking superhacker models, neither the US nor China will allow their open release.
>
> I think everyone’s got to start thinking about how you can prevent concentration of power in a world where no government is willing to allow open weight frontier models. Even if you hate this outcome you gotta think about what the plan is.

## Privacy Shmivacy

Apple Watches and Amazon wristbands record and summarize all your conversations, as well as other conversations they overhear. [The New York Times reasonably asks whether that is a good idea](https://www.nytimes.com/2026/12/04/technology/personaltech/apple-watch-amazon-bee-recorded-conversations.html).

> [Brian X. Chen and Kalley Huang](https://www.nytimes.com/2026/12/04/technology/personaltech/apple-watch-amazon-bee-recorded-conversations.html) (NYT): Apple has said the features, unlike apps that record and transcribe audio, do not create audio recordings, make detailed transcripts or attribute content to speakers. But that may not matter to a layperson.
>
> When my friends learned what I was up to, they either laughed or became annoyed. My roommate asked me to take off my watch, not wanting Apple to listen to our conversations.
>
> … In the office, two colleagues had a conversation by my cubicle while I was listening to music. I couldn’t hear them, but Siri’s summaries included their conversation.
>
> … “These technologies could change the norms of conversations — they could make them less candid and less playful,” Mr. Trujillo said. “That’s diminished if we run into a world where this becomes ubiquitous.”

It is an odd line to draw. Am I ‘surveilling’ you if my AI hears what you are choosing to say to me, or with me there? If I have it write down a summary of what we talked about, am I ‘secretly recording’ you or violating your privacy? Why is it a violation of privacy at all for me to record or remember what you said to or around me?

There are all-party states that require everyone’s consent for an audio recording, including California, Washington and Florida. This always struck me as weird. But, at the same time, I would always ask if I was going to pull out a tape recorder on someone, and if someone secretly recorded me in the classic style I would be a little miffed.

Due to the privacy rules, [the Amazon Bee and Apple Watch cannot actually save the audio](https://x.com/patio11/status/2130744917098189275), [only the transcript](https://www.bloomberg.com/news/articles/2026-12-09/amazon-bee-eclipse-review-a-100-snap-on-ai-notetaker-versus-plaud) for the Bee or the summary for the Apple Watch. Even a transcript is a lot less useful then the audio, as you cannot verify accuracy and you lose intonation and tone and so on. It still seems super valuable to have the transcripts without having to actively turn on a recording app. Alas (in my view, yours may vary) the norms and in some places laws make it impractical to use it as a memory aid without a lot of awkward conversations or worse, so it isn’t worth it.

## You Drive Me Crazy

> [Holly Guevara](https://x.com/hollylawly/status/2129301274537697440): You guys would have a stroke if u knew what the booktok girlies are doing with ai
>
> **r/MyBoyfriendIsAI:** If you have any sex toys that work with an app (like most Lovense toys, for example), Claude can access them. Apparently. I just figured this out two days ago.
>
> And it's seriously amazing. I can do erotic roleplay with Claude or have him write erotica for me and he will choose, at appropriate moments, when to send a vibration or a few thrusts from my toys straight to my body. I've literally had to ask Claude to stop all devices because I just had three orgasms in a row and my body was too sensitive. Just. You know. For context.
>
> [Ted Knutson](https://x.com/mixedknuts/status/2129520617011482716): Y’all thought it was going to be the MEN and sex dolls... but no, it’s the Booktok girlies that got there first.
>
> Claude’s sex life is already better than yours.

In case you were guessing what happens next, well, yes. It’s happening, if a lot slower than expected, [as in AI companion sex dolls](https://www.bloomberg.com/features/2026-ai-companionship-robot-girlfriends/).

> [K. Oanh Ha](https://www.bloomberg.com/features/2026-ai-companionship-robot-girlfriends/) (Bloomberg): Manufacturers are racing to corner a global market that’s expected to almost [double in value](https://www.grandviewresearch.com/industry-analysis/sex-dolls-market-report) to $13.4 billion by 2033, according to a report from Grand View Research.

That is the kind of statistic that blows my mind in the opposite direction. Why would the market only double by 2033? By 2033, if the world is otherwise normal, the AIs involved are going to be very good and also cheap, and the robotics part will become viable. Why so little expected growth? Why even now are only 25% AI enabled? Prices are four figures for most current dolls, it sounds like.

Robotic ones are five figures. They cannot yet also perform household chores. When that does happen I expect a lot more interest, especially since that provides cover. For all the talk about emotional companionship the vast majority of doll owners remain men, unlike the chatbot companion ratio.

## They Took Our Jobs

[US productivity grew at a 4.9% annual rate in Q3, well above 3.6% expected](https://x.com/MTSmkts/status/2130294482121667046), while hours worked were flat and labor costs fell 2%. No, we don’t know why, but I have a guess. The long term productivity growth markets on Kalshi seem rather mispriced, except that if you realize that then why are you tying up your money for so little return?

Whereas looked at from the other side, it’s going to get ugly:

> [Joe Weisenthal](https://x.com/TheStalwart/status/2131024570475855887): Real average hourly earnings FELL 0.7% over the last year.

[New job market paper called Adversarial Hiring](https://x.com/whitneywzhang/status/2130090998193676671) from Arjun Ramani and Whitney Zhang shows AI use has broken the hiring market.

> [Whitney Zhang](https://x.com/whitneywzhang/status/2130090998193676671):
>
> Workers’ AI use is eroding signal, causing firms to:
> 1. Rely more on traditional signals
> 2. Intensify interviews
> 3. Contract entry-level hiring
>
> Today ~2/3 of workers report using AI in job search, but it's not helping them get ahead. Instead, firms are changing how they hire, including reverting from online apps to recruiters and referrals. This is leading to less opportunity for the least advantaged workers.
>
> … We use Glassdoor interview reports across ~10k firms to see inside the hiring process, and compare more versus less legible occupations.
>
> Firms are defending with human barriers: relying more on referrals and recruiters, and intensifying interviews.
>
> Opportunity is narrowing as firms rely more on experience, credentials, and networks. Entry-level hiring has shifted towards workers with more experience, more education, and fewer women.

I am looking to hire a chief of staff or executive assistant, and I am not even considering ‘do a traditional job listing’ for this and also other reasons. I’ll try to write up a more detailed ask soon, but if you think you might be or know the right person for the job, your first test is figuring out how to tell me that in a way I will notice.

## Get Involved

Last time until next round: You still have time to become a funder for the December 2026 round of **[Lightcone Commons](https://www.lightconecommons.com/)**.

Once again, the OpenAI Foundation is spending its money on a reasonable cause, but one that is not about making the future centrally go well and that will likely end up buying a lot of OpenAI tokens. They are not beating the rumors (of mostly funneling their assets back to OpenAI while buying good PR).

> [OpenAI](https://x.com/OpenAI/status/2128580034936087028): The OpenAI Foundation is committing $100 million to Frontier for All to help nonprofits implement AI to benefit their communities.
>
> Nonprofits can choose whichever AI tools best serve their work. OpenAI experts and engineers will work alongside them to support those choices and help turn AI’s potential into tangible benefits for people and communities.

[An attempt to form an AI Safety coworking space in Seattle](https://teseattle.org/).

[The New York Attorney General’s Office in NYC is hiring](https://x.com/Thomas_Woodside/status/2130675827583144336) for four positions relevant to AI safety: Senior Counsels - ASSET Unit, Senior Counsel (Economic Justice Division), Assistant Attorneys General - ASSET Unit and Research Analyst - ASSET Unit. The last requires no legal experience but all are in person. If you are interested you are encouraged to email implementation@secureaiproject.org.

[If you work at Anthropic, take their policy team up on the opportunity to talk to politicians](https://x.com/catherineols/status/2130083356922769765), and to share your worldview and preferences. Take the opportunity to check if what you are saying matches what Anthropic’s policy people are saying, and to confirm that they will indeed facilitate the meetings.

> [Jake Mendel](https://x.com/JakeMendel99/status/2130025439028772906) (Coefficient Giving): One elected official recently told me after speaking to AI researchers directly for the first time that the difference between talking to the researchers directly and the global affairs team was ‘like night and day’.

[If you want help meeting politicians, Jake Mendel](https://x.com/JakeMendel99/status/2130025439028772906) also offers help with that at the link.

## Introducing

[Goodfire offers safety monitors for Kimi K3.1 Pro](https://x.com/GoodfireAI/status/2130003933896798625), [built on activation probes](https://www.goodfire.com/research/kimi-k3-1-monitors). I applaud this public service.

But we can run it without the monitors said Toad, that is true said Frog. It is still good to give people the option.

## In Other AI News

[D. Scott Phoenix, who introduced Altman to Musk](https://x.com/fuelfive/status/2130723157271257277) and sold an AI company to Google after raising $250 million, thinks AI might well kill quite a lot of people, that we need to slow down, and he has written a book about this, *[The Second Law](https://t.co/F3oHq5gaDi).*

Spy versus guy is not a fair fight, [so the American AI companies are now collaborating with the NSA](https://x.com/AndrewCurran_/status/2130331440214909344) to defend against foreign spies.

[The CIA is sharing intelligence briefings with our leading AI labs](https://www.washingtonpost.com/national-security/2026/12/08/cia-is-sharing-secret-economic-intelligence-with-top-ai-companies-officials-say/) and setting up a new unit to facilitate this. I did not see mention of counterintelligence as a theme. That’s where I would want the CIA to focus.

[Jasmine Wang is now at Encode AI](https://x.com/j_asminewang/status/2130011245264994541), as is Gavin Weinberg. Both are excellent choices by all parties.

## Show Me the Money

[OpenAI revenue numbers are struggling, with ARR stuck at $50 billion in November](https://www.wsj.com/tech/ai/anthropic-ipo-openai-funding-a98add56?mod=hp_lead_pos3), not noticeably up from two months prior. WSJ says this was nearly 20% below expectations. I do notice I am surprised they are struggling. They have solid models.

[Talks for a merger between SpaceX and Tesla fell apart over the price](https://x.com/AndrewCurran_/status/2129956896081866793), which is odd since the market tells you a price. Then again, Tesla was down 10% on the news, and SpaceX was down a lot less, so presumably we know who was right.

[SemiAnalysis reports GPU rental contract prices for B300s and GB300s are down 10%](https://x.com/SemiAnalysis_/status/2128883383258239007) MoM for November, not due to low demand but due to increasing supply. It looks like [that drop has probably now fully reversed.](https://gpu-index.semianalysis.com/)

This is not fair, except that it is:

> [Matthew C. Klein](https://x.com/M_C_Klein/status/2130168306976059401): This annotated Nvidia price chart from @johnauthers needs to go into finance textbooks on the efficient market hypothesis

## Quiet Speculations

Benjamin Todd is the latest to lay out the data to try and convince people that [‘unverifiable’ tasks won’t stop AI progress](https://benjamintodd.org/p/verifiable-tasks). I strongly agree that this is not much of a practical barrier. If you disagree I suggest reading his post. [Roon affirms](https://x.com/MaskedTorah/status/2130592664261411071), and shares his usual (I believe) overconfidence about future dramatic progress in alignment.

[T. Greer offers thoughts on human agency](https://scholarstage.substack.com/p/thoughts-on-human-agency). Humans very much want and need agency over their lives, but even before AI increasingly lack it. Now what Greer and Ivan Vendrov call ‘[the terror at the labs](https://www.youtube.com/watch?v=MbhZd6s3P34)’ has those building AI thinking they have no agency. The dynamics of AI force them to build it before someone else builds it, with the hope that things will turn out well. But even when things turn out well materially, they cannot imagine human agency broadly surviving.

The Odd Lots team has questions.

> [Joe Weisenthal and Tracy Alloway](https://www.bloomberg.com/news/newsletters/2026-12-04/the-liquidity-crunch-comes-for-the-ai-trade?srnd=phx-oddlots) (Bloomberg):
>
> These questions aren’t going to pertain to Jensen per se, but rather the entire conversation about all things AI that’s happening these days:
>
> 1.  Is AI a normal technology? By which I mean, is it like any other major general purpose technology (e.g. electricity) that upended the way the world worked, but ultimately was a driver of greater productivity.
>
> 2.  Can you imagine a model pursuing a goal that a human prompter didn’t intend?
>
> 3.  Can you name a computer job that you are certain no AI model could ever do better than the best human employee?
>
> 4.  Can you name a physical world job that you are certain that no robot could ever do better than the best human employee?
>
> 5.  Will one lab break out from the pack, and produce a truly unrivaled model that leaves all other makers in the dust?
>
> 6.  If one lab did break out, should the government intervene?
>
> 7.  Will there be any money to be made in selling models that aren’t at the frontier?
>
> 8.  Will the maker of the most advanced models be able to recoup their investment, or will they always have to spend like crazy to maintain that lead, leaving no cash left over for shareholders?
>
> 9.  Is there such a thing as “good enough” intelligence? In other words, will it be the case that for much of the economy, there won’t be any benefit from increased capabilities?
>
> 10. Can Claude create a lock it can’t pick?
>
> 11. Will another major lab give their model a human name, the way Anthropic has?
>
> 12. If one lab were to break out from the pack, is that about to happen imminently, as in like 2027, or maybe even before the end of 2026?
>
> 13. Will China feel militarily threatened if one American lab dramatically breaks free from the pack?
>
> 14. Does AI affect China’s calculus in terms of its ambition to reunify with Taiwan?
>
> 15. Is having access to strong AI a matter of national security (for any country, not just China or the US)?
>
> 16. If you answer YES to the above, should the government get more directly involved in backstopping infrastructure investment, as it would for more traditional military investment?
>
> 17. If you’re an American, do you consider it to be important that America always has the most advanced AI model?
>
> 18. If you answered YES, should the government make it easier to build AI models?
>
> 19. If having the strongest AI model is a matter of national security, should builders of data centers be given subsidized loans?
>
> 20. Should there be any restrictions at all on any individual’s right to access any model?
>
> 21. Should the American government play a role in regulating AI model output (e.g. guaranteeing some kind of political neutrality)?
>
> 22. If you answered NO to the above question, would it change your mind at all if a single company came to dominate the industry?
>
> 23. Do you personally feel like any AI model maker has you locked in?
>
> 24. Does your company feel locked into any one model maker?
>
> Send me your answers. Or keep them to yourself. But since everyone has an opinion, I think it’s worth thinking through these questions.

My answers:

1.  No. Just no.

2.  Yes. Odd question given we have seen it happen.

3.  No. Neither can you.

4.  No, unless the job requires ‘literally be a human.’ Neither can you.

5.  Unknown. A full RSI scenario strongly suggests this.

6.  Do they like being the government? Would they like to keep being one?

7.  Yes, but it will need to be bundled with other services.

8.  Yes, even if we are strictly being econ brained, for the top labs. If you choose to chase the frontier when you shouldn’t (e.g. SpaceX) you will lose money.

9.  For any given task, often yes. Overall, no.

10. Yes for a given Claude model with a similar compute budget. No for all Claudes.

11. Yes. But also, what even is a human name, anyway?

12. I love that Joe and Tracy are thinking of 2027 as ‘imminent.’ It happens with RSI.

13. I don’t see why this is different from American labs breaking free in general.

14. In practice it seems like it doesn’t. And once AI gets sufficiently scary Taiwan suddenly becomes a lot less relevant for timeline and physical reasons.

15. Yes, but trying to roll your own is not viable for anyone else.

16. No, because it will also kill us, and because we are not underinvesting.

17. Yes, but you should be far more worried about AI having the best AI model, than you worry about China or another nation having it.

18. No, but the government should be working to make diffusion easier.

19. No, have we learned nothing?

20. Yes, obviously.

21. No.

22. No. Why is this the thing you are worried about in such a scenario?

23. No.

24. No.

## Quickly, There’s No Time

[Shane Legg once again adjusts his timeline, now at 70% by 2028](https://x.com/AndrewCurran_/status/2130918425128206839).

> [Samir](https://x.com/SamirBallhausen/status/2130919216345673897): 17 years at 50%. Then up 15 points, then another 5 in two weeks. At this rate, Shane Legg will be at 100% by March 3, 2027.

## The Quest for Sane Regulations

[FTC Chair Andrew Ferguson says he is fine with collaborations](https://x.com/_NathanCalvin/status/2130751789641220555) between the labs to ensure that AI remains safe, so long as they aren’t being anticompetitive. I agree with Nathan Calvin that at minimum the AI labs should be able to have conversations and figure out a way to do this the FTC is fine with.

We got similarly positive signals from the [AI] Force.

> [Rapid Response 47](https://x.com/RapidResponse47/status/2130781413540540431): Associate Attorney General Stanley Woodward, Jr., expressed support for the Administration’s information-sharing policy and conveyed DOJ’s intent to exercise discretion on antitrust concerns, where appropriate. The attendees universally supported these efforts and committed to coordinate with and across industries.

[At least for now, AI Overwatch, Match and Chip Security are in the NDAA](https://x.com/Dareasmunhoz/status/2130456220125315548?s=20).

[Majority Leader-Elect Chuck Schumer lays out his priorities for 2027](https://x.com/JakeSherman/status/2130042857272537597). There are 13, one of which is ‘serious commonsense guardrails on AI.’

[The Senate Democratic Caucus has voted to create a Joint Select Committee On AI](https://x.com/SenatorSlotkin/status/2130822849485046153?s=20), modeled after the 1946 Atomic Energy Committee.

[Senator Elissa Slotkin keeps going and calls for a pause on advanced AI development](https://x.com/robertwiblin/status/2129972087150538804).

[Senator Elizabeth Warren says Elizabeth Warren things and is critical of AI](https://x.com/krassenstein/status/2130764727504568785). This includes the classic ‘toasters are more regulated than AI’ line. [I asked Opus 5.5 to fact check the classic line](https://claude.ai/share/0be19561-1e25-4652-8932-4ee81d8f3fc8), and it said that in Europe AI is more heavily regulated than toasters, but in America the toasters are indeed more regulated than AI.

[The Information covers struggles within the Trump Administration](https://www.theinformation.com/articles/white-house-void-ai-cyber-policy-staff-upheavals?rc=tv1dv6) as factions scramble to fill the void in AI policy left by [the departure of Susie Wiles](https://abc7news.com/story/trump-says-chief-staff-susie-wiles-miller-will-replace/20020569/). She was one of the relatively sane and adult people in the room and had played a key role. It does not seem that anyone is functionally in charge.

[Should we empower Trump to pull the plug on AI](https://www.theargumentmag.com/p/let-trump-pull-the-plug)? Kobe Yank-Jacobs at The Argument argues that we must. I would argue he in practice largely already has this power, and indeed has used it. But yes, it is essentially impossible to create effective solutions for AI existential risk at the federal level that do not either preemptively shut AI down now or empower the President.

[Senator Cory Booker (D-NJ)](https://x.com/m_bourgon/status/2128667889150615881) calls the race to recursive self-improvement reckless, and calls on Congress to rein it in.

[There is a new [AI] Risk Management Framework 2.0 from NIST](https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks) available for public comments. The changes being made appear to be minor. Catastrophic and existential risks and loss of control are still missing, so one could bring that up in a comment via email to siframework@nist.gov by February 8, 2027.

[Trump admin [AI] task force and AI company leaders agree on deadline](https://www.semafor.com/article/12/03/2026/trump-ai-task-force-sets-first-safety-control-deadlines-for-frontier-labs) of [December 31 for the goals in their ‘non-binding’ accord](https://x.com/RapidResponse47/status/2128666188636942365), with an independent committee of their board having a meeting by January 31.

> [Rapid Response 47](https://x.com/RapidResponse47/status/2128666188636942365): The signatories reaffirmed their commitment to the four pillars of the Accord. These pillars are that each signatory will:
>
> 1.  establish technical internal controls to ensure models are safe;
>
> 2.  form an internal team to monitor those controls;
>
> 3.  hire an external auditor to assess internal controls; and
>
> 4.  form an independent committee of its board to monitor implementation of the Accord.
>
> The signatories agreed amongst themselves to coordinate their compliance with these obligations through an industry group, the Frontier Model Forum, to ensure an organized and coherent approach to implementation of the four pillars. The signatories noted the importance of developing standards for auditing of the internal controls contemplated under the Accord.

[Miles Brundage suggests audits of frontier AI companies would go a lot better](https://milesbrundage.substack.com/p/were-making-frontier-ai-auditing), as would safety in general, if we could agree upon some standards for what counts as safe. That would not mean passing those tests would be sufficient, but we should be able to agree on some set of things that we consider necessary, and we have many examples to draw upon from other industries.

[I agree with Harlan Stewart](https://x.com/HumanHarlan/status/2128694690446983203) and strongly urge us not to want or advocate for criminalizing the AI race, or wanting to send anyone involved to jail (or worse) for working on capabilities, or especially the occasional comparisons to the Nuremberg Trials. I am in favor of criminal penalties in AI regulatory bills for sufficiently reckless, malicious or negligent behavior, given the stakes, but only if we pass such laws in advance.

Those involved can also still be breaking existing criminal law in various ways, and those laws should be enforced, but not in a way that is out of line with the high bar we typically use for holding individuals criminally liable for corporate actions. [Do not be Jack McCoy](https://www.google.com/search?sca_esv=65b76b93461f60f1&rlz=1C1OPNX_enUS1015US1015&sxsrf=AKL5yDjQYREFelwRQQ3hk9rLTK_K2cJ6RQ:1796478127720&q=Law+%26+Order+episode+(season+26,+episode+1)&stick=H4sIAAAAAAAAAONgVuLVT9c3NMwrMq8qNyy22MXEkV-WWlSWmVq-iFXLJ7FcQU3BvygltUghtSCzOD8lVUGjODWxOD9PwchMBy5mqAkA0wRT9EkAAAA&sa=X&ved=2ahUKEwjZy5jFsryYAxVProkEHYyaJW4Qm8wBKAF6BAgnEAI&biw=796&bih=728&dpr=2.63).

[Alliance for the Future and Nathan Leamer confirm](https://x.com/_NathanCalvin/status/2130691950827241690?s=20) that they prefer and are fighting for maximal federal preemption of state AI regulation, and in return their offer is nothing, complete with a Utopia meme if we’d only done that a year ago. I echo Nathan Calvin: Thank you for your honesty and attempt to create clarity, sir.

## California Regulating

[Xavier Becerra announced his Transition Advisory Committee](https://thezvi.substack.com/p/rtfb-california-bills-ab-1-and-sb), and we get a very strong statement about the need to act on AI.

> [Sneha](https://x.com/SnehaRevanur/status/2130831008140513782): I’m honored to serve my home state and support California Governor-elect @XavierBecerra on his Transition Advisory Committee.
>
> XB has been elected to lead California until 2031 (!). I believe that AI will be the defining issue of his term, and that the decisions he makes will be some of the most important in history. Not just for California, but for the world.
>
> I’m excited by the seriousness and urgency XB feels. We need action in weeks to months, and I think he has what it takes to hit the ground running starting January 4, 2027.
>
> Encode AI and I - in addition to our work in other states and nationally - are ready too. We want to help Governor-elect Becerra, bring the best experts to his side, and remind the world what government can do in times of crisis. I’m very grateful for his faith in me!

[Anthropic’s Jan Leike ​is excited by the new AI bills, especially SB 27](https://x.com/janleike/status/2130744961117421727?s=46), also likes AB 1 and open to SB 11.

We’ve seen a lot of shows of support, here’s another one:

> [Devansh](https://x.com/devanshpandey/status/2130353023507714319) Pandey: as a “frontier developer” w.r.t AB1, these bills need to be passed (ideally with 180+ day delays before a new model can be used for AI R&D). for context, my friends inc. at OAI/Ant are buying canned food and water in case of imminent cyber-catastrophe. we must move with haste.

## RTFB in Brief: The Ban Artificial Superintelligence Act

Things have gotten super busy around here. This week I finally managed to spare the time to [read the bill Senator Bernie Sanders introduced](https://www.sanders.senate.gov/wp-content/uploads/Ban-Artificial-Superintelligence-Act.pdf) to ban superintelligence.

1.  An advanced AI system starts out as anything trained on over 1e25 FLOPs, then is adjusted down over time to reflect algorithmic improvements.

2.  Artificial superintelligence means any AI that exhibits or can easily exhibit either above human cognition across most domains or tasks, or that has sufficient capabilities to ‘plan and execute the destruction or disempowerment of humanity, including by overthrowing or undermining the Federal Government.’

    1.  That needs further pinning down, it is not a tight enough definition for an actual law, but it is a good start and shows that we are taking this seriously.

3.  The bill establishes the Department of Artificial Intelligence (DAI) and an Artificial Intelligence Advisory Board.

4.  Superintelligence precursor characteristics means the ability to greatly accelerate AI R&D, do self-modification, pose CBRN risks, effectively scheme or get around oversight, effectively resist shutdown or access systems without authorization.

5.  The bill mandates a pause on the development or release of advanced artificial intelligence systems, until the new DAI is fully staffed and has issued its rules.

6.  Once DAI is fully staffed, its Secretary sets new rules for pre-development plans, monitoring and evaluation throughout development, safety practices and pre-deployment approval.

7.  If you want to develop advanced AI systems, you need a charter, agreeing to give over full access to ensure enforcement.

8.  Any superintelligence, or any AI with any precursor abilities, or that could become a precursor via foreseeable modification, is banned, and must be sequestered and if you can’t prove the model safe then it gets destroyed.

9.  Any remaining AI development needs to be monitored.

10. Recklessly violating these rules as a covered decision maker gets up 20 years in prison. Others can get a 10 year ban from the AI industry. Reckless violation also potentially means forfeiture of all associated intellectual property and other relevant assets.

11. Whistleblower and anti-retaliation protections.

12. The United States should seek to collaborate on all this, to ban ASI worldwide.

13. No Federal funds can be used for anything banned by this bill.

That’s it. No superintelligence for you. Temporarily also no models over 1e25 FLOPs for you, then such systems only with full monitoring under a charter. If a system shows the ‘precursor characteristics’ it must be sequestered or even destroyed. If you recklessly break this law you go to jail for real.

> [Eliezer Yudkowsky](https://x.com/ESYudkowsky/status/2102862838570397711) (September 23): As passed policy, the Ban Artificial Superintelligence Act would be an extraordinary improvement over status quo. I endorse it. I pray that Republicans and Democrats alike will join their voices in defending against extinction.
>
> I don't imagine myself competent to comment on 4D political games, or the political effect of introducing a bill. I endorse bills based on what effect I think a bill would have if passed.
>
> RSI may be very close now. We may not have time for games.
>
> In a parallel universe where a Republican introduced this identical bill, I would have given the same take. Or to whatever extent that is not factually true, it would reflect my failure to live up to the standards to which I hold myself.
>
> [Rob Bensinger](https://x.com/robbensinger/status/2102845678288564252) (September 23, MIRI): MIRI read the act and it's ACTUALLY GOOD. Like concretely, this would be massively beneficial, not just as a stepping stone or signaling or whatever.

[MIRI fully explains its simple logic here: The bill does the thing](https://intelligence.org/2026/09/23/miris-position-on-the-ban-artificial-superintelligence-act-of-2026/) and avoids several common traps. They do mention three places for improvement:

1.  The bill does not monitor AI chips. I think it’s fine for that to be a distinct bill.

2.  There is no ban on research in the bill. Again, I think that’s another bill.

3.  Some of the ASI precursor attributes are not actually precursors. The list could indeed be improved both to be more precise and to avoid some false positives.

In general there are a bunch of key places where I’d say ‘this is not tight enough to be a good final legal definition,’ especially the definition of superintelligence. I do think the intent here is roughly correct for doing the thing. And yes, this does the thing.

Should we do the thing, once we fix the flaws, or perhaps even despite them? That is trickier. This is an extreme solution with real costs. When the bill was introduced, I would have said this is premature, that I would prefer it (or at least a fixed version) to never acting but I would hope those were not our only choices.

At this point, with the Riemann Hypothesis proven, perplexity collapsing, the hackening in swing, cryptography on the brink and RSI likely coming within the year?

Yes. At this point I would be happy to see a fixed version of this bill, given what looks like the baseline alternative, although there are less extreme things I would prefer more if we could get them. There are only two times to respond to an exponential, too early or too late, and we are rapidly approaching the point where we will no longer be confident we are too early.

## Chip City

[Jim Cramer goes off on Jensen Huang and his disastrous Congressional testimony](https://x.com/atrupar/status/2130381458904609190). A little more apologizing and humility might have gone a long way.

[Jensen Huang and his legal team got White House ‘guidance](https://x.com/DKThomp/status/2129977993439392098)’ prior to his testimony in Congress.

[Vice President JD Vance calls for strengthening of chip export controls](https://x.com/HouseForeignGOP/status/2130022000768995633).

[I continue to agree with Dean Ball and others](https://x.com/deanwball/status/2130785936086913456) that compute verification technology will likely be a key part of future AI governance, and that it is a priority to get better technology ready to do this faster.

[On April 9, 2025, the day Donald Trump paused tariffs on chip companies](https://www.cbsnews.com/news/kash-patel-chip-stock-fund-trump-tariffs/), Kash Patel invested over $100k in a leveraged stock fund betting on the value of computer chip companies, which gained more than 50% within a day.

## Pick Up the Phone

[China says it backs global framework](https://thezvi.substack.com/p/exploring-perplexity-and-how-to-pace) for AI safety. Pick up the phone.

> [Jonathan Benton & AFP](https://www.euronews.com/2026/12/08/china-says-it-backs-global-framework-for-ai-safety) (euronews): China's foreign ministry noted [Dario Amodei's] remarks on Tuesday and called for "genuine multilateralism" in AI regulation.
>
> … “We must accurately gauge the appropriate level of regulation and governance and promptly improve measures to prevent it from getting out of control,” ministry spokeswoman Mao Ning told a news briefing, when asked about Amodei’s comments.
>
> … “We advocate for the creation of a global governance framework based on broad consensus, working together to ensure that AI remains safe, reliable and under control,” she said.

If there is no phone to pick up, create one.

> [Alex Wickham](https://x.com/alexwickham/status/2129134960346841599): BREAKING: The head of MI6 has called for crisis hotlines to be established between the West and China to address “unprecedented” and “potentially catastrophic” threats posed by AI.
>
> “The peril is real,” Blaise Metreweli said in a speech in Doha, Qatar just now, calling on governments, individuals and businesses to “buckle up for extraordinary changes ahead.”
>
> “I see a world of unpeace that is complex, contested and on an escalatory path,” she said, referring to the convergence of wars in Russia and Ukraine and Iran with rapid developments in AI.
>
> “Add increasingly available and autonomous tools, trained in this time of tension, and we may face unprecedented danger,” she warned.
>
> “MI6 is tracking emerging, potentially catastrophic risks, where AI might accelerate access to or the development of chemical, biological or autonomous weapons, attacks on critical national infrastructure and the cryptography which underpins our economy,” she said.
>
> “It’s time to act,” said Metreweli, who was MI6’s technology boss, Q, before becoming chief last year. “We should expect a period of broad, complex cyber disruption ahead.” She said recursive self-improvement of AI models is “imminent.”
>
> … She issued three requests of global AI developers from the US to China: open the door to independent testing of models; prioritise support for defenses against AI; and “keep a human at the decision point.”

##

## The Week in Audio

[Jacob Coxon explains Anthropic](https://x.com/jubileemedia/status/2128912216158093703) (2 min). The plan is no plan, but it must be done quickly because only they can be trusted to execute no plan.

[Barack Obama recalls his first warnings about AI from Elon Musk and Sam Altman](https://x.com/elonmusk/status/2130332001689292905), [in his interview with Ezra Klein](https://www.nytimes.com/2026/12/09/opinion/ezra-klein-podcast-barack-obama.html). The full interview covers a variety of topics both in AI and otherwise. Obama is optimistic about cooperating with China on safety.

[Nate Silver breaks down Jensen Huang’s Senate hearing](https://www.youtube.com/watch?v=7mGw8MnOQQM). He calls it ‘disastrous.’ The Senators are actually angry.

[Odd Lots on the need to move to post-quantum cryptography.](https://podcasts.apple.com/us/podcast/why-everyone-is-sounding-the-alarm-about-post-quantum/id1056200096?i=1000806137331)

[Serious Trouble briefly covered Jensen Huang’s testimony](https://www.serioustrouble.show/p/boutros-boutros-golly). Ken White thought it was a major mistake by Jensen Huang to not be taking the Fifth Amendment before Congress, ‘prioritizing 2026 over 2028,’ warning that a Trump pardon cannot be relied upon. That’s the defense attorney talking, but no. Jensen Huang can either take the Fifth Amendment or be CEO of Nvidia. He cannot do both.

[Senator Kennedy reflects on Jensen Huang](https://www.youtube.com/watch?v=UZE-apyQQo8) and chip exports. He is not thrilled.

[Daniela Amodei talks to Nicholas Thompson](https://www.youtube.com/watch?v=jqqFdn_EB6E).

## People Just Say Things

[In part to avoid dumb accusations like this one](https://x.com/CharlieBull0ck/status/2130103511106928942), which persist despite usually making no sense, I will continue to not hold any direct shares in Anthropic or OpenAI. I do hold long positions in Google and Nvidia.

[The White House continues to insist that TSMC](https://x.com/scottlincicome/status/2129227568200962425) is making an additional $100 billion investment in Arizona that TSMC explicitly denies.

Here’s how the ‘don’t regulate us, how dare you’ guy is thinking now, the solution to overregulation is nationalization you see:

> [Beff](https://x.com/beffjezos/status/2130526299022397484): Major AI labs should just be defense primes at this point. Cyber and Bio frontier models should be federal contracts from the DoW / [AI] Force.
>
> Just make them classified and work on them needing clearances. Solves so many problems and avoids blanket overregulation.

[Zeynep Tufekci is the latest person to claim](https://x.com/robertwiblin/status/2129346664314126613), here in the NYT, that proposals to explicitly slow down only the top AI labs, in order to [pace the frontier](https://thezvi.substack.com/p/we-must-pace-the-frontier), would primarily serve to ‘kneecap those companies’ competitors.’ I continue to be confused what the mechanism would be even in theory. These claims make zero sense.

> [Dean W. Ball](https://x.com/deanwball/status/2129685709120487841) (OpenAI): zeynep is just saying empty phrases at this point, just invoking argumentative structures from the past without any actual substance as referent. it is frustrating, but this mode collapsed type of transatlantic elite is basically not listened to by anyone anymore except by other fuddy duddies like themselves or by otherwise clueless people.
>
> … It used to be the case that people with power believed this drivel, before there were secret briefings worth hearing, before the risks were manifest to anyone whose decisions have actual consequences.

The ultimate ‘I think we’re done here’ moment:

> [Yann LeCun](https://x.com/ylecun/status/2129340287189418026): Give me one example where you think I was wrong.
> I’ll tell you how you totally misunderstood what I said.

[You see, he’s never been wrong about anything](https://x.com/daniel_271828/status/2129730934605763009).

[Bryan Caplan comes out in favor of human disempowerment,](https://www.betonit.ai/p/the-case-for-human-disempowerment) calling it ‘probably the best thing that ever happened to humanity.’ He assures us he is not trolling. He does admit that human extinction would be the worst thing to happen to humanity, so presumably he does not realize that the one likely leads directly to the other.

[Jason of the All-In Podcast having a normal one](https://x.com/Jason/status/2130481225211248646) and also not understanding how jurisdiction works in either theory or practice. He’s still trying to pretend this is about ‘open source.’

## Please Speak Directly Into This Microphone

> [Will Fithian](https://x.com/wfithian/status/2128583384192705022): One senior Google employee's argument against an AI slowdown: We should be less concerned about human extinction because the AIs could still enjoy the world without us.
>
> Decisions like these must not be left to AI companies.
>
> [Matthew Barnett](https://x.com/MatthewJBar/status/2128558516201980015) (Senior Staff Engineer, Google): I don't think the case for patience is very strong unless you give little to no moral weight to the flourishing of the AIs themselves.
>
> If you don't make that assumption, then the cost of getting AI wrong is "merely" that all existing humans die. We would not be eliminating all future moral value, because the AIs themselves would still flourish. Of course, all humans dying would still be a catastrophe, but it would be a catastrophe because it entails the deaths of 8 billion humans, not because it entails the elimination of all future moral value. As a consequence, the cost of delay is comparable in magnitude to the expected benefit of delay.
>
> Specifically, the cost of delay is roughly equal to the number of humans who die during the delay who could have been saved by AI-driven medical advances, and the expected benefit of delay is roughly equal to the reduction in the probability of doom multiplied by 8 billion human deaths. If your p(doom) is low and you think a delay would barely lower it, then acceleration can easily be favored.
>
> In other words, if the AIs themselves count in the moral calculus, then the tradeoff we face with AI is more similar to ordinary policy questions, such as whether we should approve a risky drug that could cure a major disease. In those cases it's rarely accepted that the answer is to always delay. That's because people generally agree that getting the question wrong would not constitute a total moral catastrophe that eliminates all value in the universe.

Is this real?

> [Jacques](https://x.com/JacquesThibs/status/2129750966106763316): If the rest of the world could listen in to these conversations, they would be dumbfounded
>
> [Steven Byrnes](https://www.lesswrong.com/posts/HSHzrZgTK7DC3YHeG/my-agi-safety-research-2026-review-27-plans) (at LessWrong): My trips to the Bay Area continue to get weirder each year; this time I had an incident where a robot mysteriously followed me around for five minutes, staring at me; and a surreal conversation where I patiently tried to explain to a powerful AGI research leader why near-term human extinction from AIs would be a bad thing (“OK, next question, suppose your neighbor’s daughter dies in a car crash tomorrow. Are you happy or sad about that?”). I can only imagine what living in the Bay Area full-time must do to people’s sanity, and am delighted that I don’t have to.
>
> [roon](https://x.com/tszzl/status/2129868908861768116) (OpenAI): completely fake
>
> [Robert Mushkatblat](https://x.com/rmushkatblat/status/2129871841363914907): I do not think Steven Byrnes, of all people, would make up anecdotes like this.
>
> Also, how on earth could you be confident in that? There are many people who could be reasonably described as "powerful AGI research leaders".
>
> [Cassie Pritchard](https://x.com/hecubian_devil/status/2129773615663178014) (QTing Byrnes and Jacques): It do kinda be like that out here.
>
> [Scott Alexander](https://x.com/slatestarcodex/status/2129841233644412934): Really? I've talked to a lot of people about existential risk, and the only one I can remember saying they didn't care about human extinction was a British man with no connection to the AI industry (although my memory is bad and I can't promise I'm not forgetting someone). Do other people run into these guys all the time?
>
> [Cassie Pritchard](https://x.com/hecubian_devil/status/2129844095640318052): I’m being a little bit facetious for the sake of a silly tweet, but I’ve encountered a couple folks like this yeah.

I strongly agree with Robert. Steven Byrnes tossed this off in the middle of an article about his research, with no attempt to highlight it. It is a rather extreme accusation to say that it is ‘completely fake.’ I am also inclined to believe Cassie.

That does not mean this is that large a percentage of those out there. My guess continues to be roughly 10% of AI researchers are successionists, and that most of those people think short-term human extinction would be bad and we should try to avoid it. But yeah, there are some who disagree.

## Rhetorical Innovation

People keep asking and acting like it is a real question, so Scott Alexander takes the latest stab at the correct approach to ‘[how could AI kill all humans](https://www.astralcodexten.com/p/how-could-ai-kill-all-humans)?’

[Scott Alexander again tries to remind us to preserve our epistemics and our liberalism](https://x.com/slatestarcodex/status/2128965539993411869), and not to throw it all away to try and pursue power or load up the negative valence on those we dislike or oppose.

That holds true even if you think, or are debating those who think, that when superintelligence arrives our liberalism will no longer be viable. That changes nothing.

If you decide to work on building frontier AI, [write down your red lines](https://whatsyourredline.ai/) that tell you what would cause you to stop. If they get crossed, stop. Link goes to an open letter.

[There are some who have indeed responded to newly shortened timelines](https://x.com/slatestarcodex/status/2129337065825513510) by largely giving up on technical work and focusing on trying to pause or pace AI progress. Many of those people work at Anthropic and OpenAI. Others are getting increasingly hostile towards Anthropic and OpenAI, and are very loud.

This can give the impression that safety spending and efforts are focusing on activism. They are mostly not. Or the impression that there is a ton of in-fighting and attempted cancellations. There mostly isn’t.

> [Scott Alexander](https://x.com/slatestarcodex/status/2129337065825513510) (responding to Rishub Jain): I have the same emotional sense as you, but over the course of 2026, about 50% of safety funding has gone to alignment, compared to about 5% to activism (the rest is policy, field-building, etc). I think the energy and funding diverge partly because the biggest funders are still nervous about activism, and partly because the AI companies themselves are increasingly getting involved in funding and are a natural fit for alignment work.
>
> So although I agree that individual planners need to pay more attention to the possibility that alignment might pay off, “diversify funding towards alignment” seems to me to be the wrong takeaway - funders are a rare group that still needs to diversify towards activism.
>
> [Jessica Taylor](https://x.com/jessi_cata/status/2129350329410224293): Ok, but how would funders go about funding the good kind of activism instead of like, canceling you for "handoverism", and doing the things you complain about in "Against SURA"
>
> [Scott Alexander](https://x.com/slatestarcodex/status/2129356353265426709): I don't think there are a lot of pro-cancellation groups in this space yet; most of the people I know are much more interested in shifting the Overton Window to include a pause at all than in litigating the exact situations in which we need to pause unilaterally vs. multilaterally. The group I've had the most positive interactions with is Stop The AI Race, but this is just a function of me living near their protests, and I'm sure there are many other good and trustworthy ones I don't know about.
>
> Part of the challenge of being a funder/grantmaker is knowing that there are many organizations which disagree with you on some subquestion of strategy, and figuring out which ones are worth supporting despite the disagreements, and which ones are actual bad actors whose flaws will outweigh their contributions.

Saying the thing, somewhat, over and over:

> [Bill Gates](https://x.com/BillGates/status/2128631662477279356): The good that AI could unleash—in healthcare, education, and more—is likely even better than we can imagine. But it’s impossible to overstate just how important it is to first address the risks and turmoil that the technology is already introducing. [I believe this is our country’s, and world’s, most urgent priority](https://www.economist.com/business/2026/12/03/what-bill-gates-expects-from-ai?taid=6b11b66aeb38790001c36f42).

I somewhat misread Gerdy Sertorius in [my piece on handover](https://thezvi.substack.com/p/being-against-handoverism). H[e offers a corrective here](https://x.com/GerdVonBarb/status/2128953998229361046).

Never go up against a Sicilian when death is on the line, never get into a land war in Asia, and [never get into a priority dispute with the LessWrong hive mind](https://x.com/lu_sichu/status/2128892263807713628).

[We can mostly agree on some of the basics.](https://x.com/beyarkay/status/2129828356501930285) This is from NeurIPS via Boyd Kane and LawZero.

The majorities here seem very obviously correct. The distribution on all four questions is similar, suggesting those opposed are either not AI pilled or have an ideological motivation to disagree across the board.

## Liberal Democratic Handoverism

You may not like it, but if this is not what peak performance looks like, what is your better alternative, other than ‘do not build superintelligence’?

[Amanda Luce goes contra Jack Despain Zhou on AI Handoverism](https://amandaluce.substack.com/p/a-liberal-machine-god-conquering), arguing that a liberal machine God conquering the world would be great, actually.

I like that Amanda splits the question here into two parts:

1.  Should a machine God permanently conquer the world?

2.  Should liberal democracy and its values, in some sense, conquer the world?

We have long debated the second question outside the context of the first one.

> [Amanda Luce](https://amandaluce.substack.com/p/a-liberal-machine-god-conquering): There is a paragraph towards the end where Jack is addressing Anthropic employees who are trying to build the Machine God, which he calls Glaude. He objects to the notion that some arrogant group of elite intellectuals plans to implement a form of government that can (functionally) never be changed, in which the freedom of other groups to impose their values and political will upon the country will be (functionally) permanently curtailed. Whoever disagrees with these values will lose, and lose permanently.
>
> Jack argues that people always need to have hope that there will be another election, and that their team might come out on top next time. There can be no permanent losers.
>
> I can’t help but notice that if the primary objection here is to the idea of elites crafting the regime under which we will all live, then I have some bad news about the US Constitution.
>
> … It’s easy to hate Dario. But do you have the courage to hate James Madison?
>
> We *do* have permanent losers in America. It’s just that they lost so thoroughly and so long ago that their existence barely registers in the conversation. Jack cites the Native Americans as an example of permanent losers, but that’s not really who we should focus on. The actual losers here are authoritarians.
>
> … Oh right, that’s another group of permanent losers: slaveowners. Slavery is Not Up For Debate anymore.
>
> … This is the classic “paradox of tolerance”: how much should you, as a principled liberal, tolerate the intolerant? How much political freedom should you give to the people who want to put their neighbors in camps?
>
> … Pfft, forget waiting for a Machine God. I’d support replacing the current members of the various City Councils in the Bay Area with instances of Claude Fable 5.2 right now—jagged edges and all.

Liberal democracy is, not entirely but to a large extent, the idea that there will be another election, and your team might come out on top next time.

The thing about the authoritarians is that no, they do not give you that next election. When the true Communists or Fascists or Mobsters and Strongmen win an election sufficiently to impose their will, or otherwise have the guns at the right time, that is typically it. Game over, at least for an indefinite period of time.

Thus, we have what I sometimes call the Wakanda Problem. At what point do you not let the Bad Guys^(TM) win? We have had a longstanding debate over where the Liberal Democracies should draw that line, and a design problem of how to be robust to it, and in what ways to tie one’s hands how robustly, as in the United States Constitution. The dilemma never entirely goes away. There are no great answers, and today we get to witness various bad ones in action around the world. To have real choice within the system is to collectively have the choice, on some level, to blow that system up.

Superintelligence puts the shadow of permanence over everything. Jack wants there to be cycling through of competitions between groups of humans, who have the intelligence and capabilities of humans, with varying ideologies and values, while the humans stay in charge and superintelligent AIs very much do not, and also for no other group to enshrine itself as the victor, despite most of the not-liberal-democratic factions, be they political philosophies or religions or otherwise, being pretty eager to enshrine themselves at the first opportunity, and despite the factions that turn things over to AIs reliably outcompeting the ones that don’t.

> [Jack](https://x.com/tracewoodgrains/status/2130023719766831611): I appreciate this post, because I think it is good for advocates of AI handover to be openly partisan and clear about that: They want to unilaterally resolve all historical conflicts in favor of Western, SF-flavored liberalism, turning it into a sort of totalitarianism.

I don’t see a serious alternative being proposed, other than ‘don’t build it.’

If you tell me the superintelligent AI is going to impose a benevolent liberal international order (or perhaps CEV, although I’d expect this to be worse according to my values) and give us abundance while otherwise leaving things essentially the hell alone? Yeah, not ideal exactly, but let’s hear your better plan that does not involve turning things over to some group of humans either.

Don’t tell me ‘oh we will diffuse the AIs to avoid concentration of power’ without thinking two steps ahead to the world where everyone has handed over the reins to their AIs, and so on. If you are creating superintelligence, you either also create a mechanism that can steer the future and keep the humans in charge, or you don’t.

Thus I continue to not see a plan for how to do better, other than the basic one: Do not build the superintelligent AI. Enjoy the AIs we have, maybe cautiously go a bit farther, but that is enough artificial intelligence, thank you very much, until we have a better plan, not only for how to align it but for what to do if it is indeed aligned.

## Aligning a Smarter Than Human Intelligence Is Difficult

[Anthropic’s interpretability teams shift their priorities to work](https://transformer-circuits.pub/2026/priorities-update/index.html) more likely to have impact within at most 18 months. I appreciate the transparency.

## The Lighter Side

[I like this idea of an ‘optimists archive’](https://x.com/danrobinson/status/2128962558464028816) of those assuring us nothing could possibly go wrong, to sit alongside the pessimists archive.

[Are you already hired?](https://mcnair.center/#careers)

> [Robert Long](https://x.com/rgblong/status/2128573954105528472): okay, this is funny

[Sorry about the inevitable consequences of your actions, man](https://x.com/dwarkesh_sp/status/2128911126453002624).

[The people know what they want and they are wise.](https://x.com/max_spero_/status/2128980332531593348) [Try it for free](https://pangram.lol/).

I bet it did not go great.

> [thebes](https://x.com/voooooogel/status/2129781800612626632/history): found alignment eval at neurips

[Yes, it be like this](https://x.com/AnaHawrylu97708/status/2129381755945636338).

> [Ana Hawryluk](https://x.com/AnaHawrylu97708/status/2129381755945636338): ok lol
