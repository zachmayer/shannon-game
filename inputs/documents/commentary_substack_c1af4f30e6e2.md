---
url: https://thezvi.substack.com/p/almost-everybody-likes-astra-63
published: 2026-12-15T13:54:39.744000+00:00
source: substack
domain: commentary
license: https://thezvi.substack.com/about
authors: Zvi Mowshowitz
---

# Almost Everybody Likes Astra 6.3

To the extent that OpenAI was ever gone, OpenAI is back.

Astra 6.3 is an excellent model. It is highly intelligent. People very much enjoy talking to it. They like its writing. Its math and science abilities are outstanding. It is creative. It works great with music and video. It can be if anything a little too persistent. Web search is top notch. And so on.

I have not coded anything recently, but have been very happy with my chats with Astra 6.3 so far. For the first time in a while I am using ChatGPT for more than a narrow set of use cases.

The downside case is that there is at least some regression in sycophancy. There are also some users who report broader issues with misalignment. My read from the model card was that alignment indications were roughly static, but this is not a good predictor of the experience of using the model in practice.

But mostly the feedback is overwhelmingly positive. It’s an excellent model, sir.

[Yesterday OpenAI also announced a new mode called Skydive](https://openai.com/index/meet-skydive/), where you use audio commands to control your Mac. Initial responses seem positive. Full coverage later.

## Table of Contents

1.  [The Official Pitch.](https://thezvi.substack.com/i/229181634/the-official-pitch)

2.  [Benchmarks.](https://thezvi.substack.com/i/229181634/benchmarks)

3.  [The Music Model.](https://thezvi.substack.com/i/229181634/the-music-model)

4.  [In 3D!](https://thezvi.substack.com/i/229181634/in-3d)

5.  [Very Positive Reactions.](https://thezvi.substack.com/i/229181634/very-positive-reactions)

6.  [Positive Reactions.](https://thezvi.substack.com/i/229181634/positive-reactions)

7.  [Now That’s What I Call Persistence.](https://thezvi.substack.com/i/229181634/now-that-s-what-i-call-persistence)

8.  [The Answers You Are Looking For.](https://thezvi.substack.com/i/229181634/the-answers-you-are-looking-for)

9.  [No, This Is Not Superintelligence.](https://thezvi.substack.com/i/229181634/no-this-is-not-superintelligence)

10. [Inconsistently Capable.](https://thezvi.substack.com/i/229181634/inconsistently-capable)

11. [Hope.](https://thezvi.substack.com/i/229181634/hope)

## The Official Pitch

They are saying you’re really going to like this one. From what I’ve seen, they’re right.

> [Sam Altman](https://x.com/sama/status/2131471538729955377) (CEO OpenAI): Some early testers said 6.3 Astra is the best at pretty much everything--coding, getting work done, making videos and games, clear communication, long-horizon tasks, etc.
>
> They assumed it was going to be a very premium model.
>
> We are excited to make it work for daily use.

[They’re also tripling subscription limits compared to 6.2.](https://x.com/sama/status/2131470545187221862)

[The official presentation](https://x.com/OpenAI/status/2131466959531442389) emphasizes 3D capabilities and video, as well as it being their best coding model ever, and shows off the model doing various things, including making the launch video itself.

Persistent mode lets Astra work indefinitely, for when the problems get hard or complex or just long. In their tests they used a 24 hour limit.

I notice that I came away from [the blog post](https://openai.com/index/introducing-gpt-6-3-astra/) feeling I had learned little other than the addition of persistent mode. Not that I came away disappointed, but that neither my mean nor variance of model quality had changed much. We are at the point where the proof is in using the model, and seeing the reactions of others who have used it.

The big positive theme I hear from those who used Astra 6.3 is they like talking to it.

> [Dean W. Ball](https://x.com/deanwball/status/2131826081845989479) (OpenAI): A year ago I’d have had the time to write thousands of words on 6.3 Astra, but I will just say it is one of my favorite models of all time. The thing that really differentiates it to me is its warmth of tone and intellect, which we haven’t seen in many frontier models this year (Claude Opus 4.5 may have been a high watermark in the characteristic I’m getting at).
>
> It feels every bit as capable (more capable, really) than the very best coding agents but also has a warmth reminiscent of the best models from the chatbot era. I love this model and I have at times struggled to put it down. I’m so glad to see others loving it too.

It is getting harder to name exciting new things only the new model can do.

> [Sam Altman](https://x.com/sama/status/2131870791688175710) (CEO OpenAI): 6.3 Astra can create complex software systems, discover new math, automate big chunks of boring work, control robots, and
>
> it can even order you a lobster salad
>
> [Henry Michaelson](https://x.com/HenryMichaelso4/status/2131880347142914329): Pretty sure even 6.2 could’ve ordered that lobster salad
>
> [agim𓍯](https://x.com/aGim_asf/status/2131871293939019920): Can it get me a girlfriend though?
>
> [Sam Altman](https://x.com/sama/status/2131880944223297841) (CEO OpenAI): probably not

## Benchmarks

The decisions on how OpenAI presents various benchmarks and comparison graphs seem rather ad hoc and selective. I appreciate that they graph effectiveness versus cost, but this is not a neutrally chosen set of graphs and charts.

Not that benchmarks are really the point, beyond confirming it is an excellent model.

Astra 6.3 is right behind Fable 5.2 in the [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) at 64, and is a lot cheaper to run as configured ($6 vs. $26 per task).

I had Astra go out and assemble the latest iteration of the giant benchmark chart crime. I think all you need to know is that Astra 6.3 and Fable 5.2, and mostly also Gemini Neon, are roughly comparable on benchmarks. Astra and Neon are substantially cheaper than Fable if you are paying API prices.

[It’s pretty good at… rocket jumping](https://x.com/flawedaxioms/status/2132279558640726078)? New all-time high score.

[Lech Mazur has it](https://x.com/LechMazur/status/2131561625970741718) as the new high on Creative Short-Story Writing Quality Ratings (but only a tiny bit above Astra 6.2, which was well in front here).

[Lech Mazur also has it](https://x.com/LechMazur/status/2132183439998636456) as the new high in Debate Benchmark Leaderboard, slightly ahead of Fable 5.2 via crushing weaker models, although Fable 5.2 won head-to-head.

## The Music Model

[Dean Ball calls this from Astra 6.3 the best AI composition he has seen so far](https://x.com/deanwball/status/2131772094686105614), a Fugue in D minor.

> [Luke Muehlhauser](https://x.com/lukeprog/status/2132162321841570144): The least important thing, but… it is a noticeably better composer of orchestral music than Sol/Astra 6.2, but still worse than Opus 5.5 or Fable 5.2.
>
> [armistice](https://x.com/arm1st1ce/status/2132171036007567705): It can do miraculously good work transcribing songs to MIDI. Completely unexpected and new capability.
> I’ve also found it’s much better even than Fable at matching an art style with my character portrait workflows. Incredible model for art.
>
> Surprisingly it’s worse at music composition than Fable. But a good listener and editor.
>
> [Noah Zingler-Sternig](https://x.com/Nostroah/status/2132202694416764933): It’s awesome with music.
>
> This is unbelievable. GPT-6.3 Astra generated this breakdown of one of my favorite songs on the first try.
>
> [Paddy with the cakes](https://x.com/Thereallamascus/status/2132231727385129157): It's a lot better at video analysis.
>
> [Wade Zhou](https://x.com/wade_zhou/status/2132216093691490481): Out of models we have access to, [it is absolute SOTA at making slop](https://x.com/wade_zhou/status/2131624858807152762) videos (complimentary, many examples now online), math, and slop videos about math.
>
> [Also, music transcription might just be solved?](https://x.com/LukeW/status/2131544195328512042)
>
> It was only weeks ago that I was discussing w/ Opus 5.5 about how to build something quite close to this. Claude thought it would be quite hard. But shame on us for forgetting that we were in the singularity. That's the bitter lesson for you: *do not* work on software, pivot to playing GTA 6.
>
> We can now go from mp4->sheet music/guitar tab/physical friggin modelling of instruments with one dumb prompt?!???? I guess video editing is also solved? ?!?
>
> Some people will dismiss the multimodal stuff as not being as important as like, catching up to Opus/Neon in coding ergonomics. That's probably true as a civilization, but oh man the 3d/video/games/music stuff is so much fun.
>
> And sorry for linking to my own video but man it really cracked me up how easy it was to make. For artists, this stuff is going to be way more frightening than the diffusion models ever were.
>
> [Robot Anton Wilson](https://x.com/burdockrutabaga/status/2132198932499349944): It’s crazy for music. In 10 minutes it identified a melody I hummed to it that I couldn’t identify for 10 years using shazam and all other models. The song was buried deep in the earthbound OST. Playing around with making music has been the most overall fun since like gpt 3.5.
>
> [Alessandro](https://x.com/polisisti/status/2132312152182559148): Not surprising: it's quite good at transcribing music
>
> Surprising, at least to me: even when it has video to supplement the audio, it gets some basic things wrong like which hand played a note on the organ, or that a note was actually played a few times, not held down
>
> [Echo Nolan](https://x.com/enolan/status/2132197074519412833) (link has a 3min video): fuckin loves moths. this is a music video using the audio input. kinda interesting but ultimately mid. n.b. there's a bug in codex cli that prevents it from hearing opus fmt audio files, and it'll happily make videos just based on analyzing the audio but it can do a workaround.

## In 3D!

It seems like every time there is a new frontier model everyone is amazed by how great it is at 3D video generation, right before we never again use that model for video generation.

> [Samuel Albanie](https://x.com/SamuelAlbanie/status/2131538096718332321) (link has cool 20 second video): ngl gpt 6.3 astra is v. v. good at video gen. no idea what that fountain whale is about (maybe some cultural reference i don’t get) but clearly sota at 1-shotting whimsical videos of granary square with realistic dimensions & 3d modelling. whole thing took 9 mins including music.
>
> [Token Gremlin](https://x.com/TokenGremlin/status/2131553197080576035): GPT-6.3 Astra solved game development.
>
> I built this in just 1 hour and 11 minutes. An entire 3D world, running straight in the browser, inside a single HTML file under 15 MB. No external assets. At this point, the only limit is my creativity. [Link to play [here]](https://sunwind-cycling-h7k9.tokengremlin.chatgpt.site/).
>
> [Shift Predicts](https://x.com/ShiftPredicts/status/2132178294355193919): Very impressive on video gen and creative work.
>
> [Robot Anton Wilson](https://x.com/burdockrutabaga/status/2132199826888822834): Agree, most creatively talented model ever and it’s not close.
>
> [Dewi-Tim](https://x.com/dewitim/status/2132199070718447902): strictly better and faster at 3D and at reverse engineering electrical circuits. hearing is super cool: can recreate mixed down recordings by ear. much better at just organising their own work, and just going at things independently but can still miss obvious things.
>
> more claude like than 6.2, if that makes sense.
>
> [Rory Watts](https://x.com/RoryWalshWatts/status/2132214158670041115): I moved back to a $100 plan on chatGPT because of it. Excellent at multimedia e.g. video / audio editing, far better and far more cost-effective than other current models.
>
> For writing reports, I still prefer Neon.
>
> For just getting work done, I still habitually defer to Opus 5.5 but that may not be the smart thing to do anymore.
>
> I think it's an excellent model, an interesting and bright thinker, and a careful talker and decent writer.
>
> [Kevin](https://x.com/LearnOpenGLES/status/2132178400361988312): It’s very strong at visual work in my limited testing. It’s the first model in codex I can talk to directly and get a good analysis on my side projects. The harness is still somewhat meh compared to Claude code.
>
> [Daniel Johnston](https://x.com/lightnesscaster/status/2132173544582779284): Love it. Amazing 3D capabilities, and native video/audio unlocks new use cases. Very smart, it's making progress on stuff that 6.2 and Fable got stuck on. And it's great to work with.

One does need to prompt well.

> [libpol.org](https://x.com/libpol_org/status/2132168020126761465): Generates garish absolute slop when it comes to 3D graphics and animation unless you prompt it VERY very carefully
>
> It is extremely capable but has zero default taste
>
> [Guy With A Pie](https://x.com/TealeafBaybee/status/2132169825715986473): Yeah I kept seeing all this crazy 3D stuff, and I couldn't figure out how people were getting such great results. I couldn't replicate them... until I realized it needs VERY precise instructions, and then the results were solid
>
> Prompt engineering is back on the menu, boys!
>
> [Brett Cooper](https://x.com/gobrettcooper/status/2132260196244152380): I'm kinda addicted. First model that convinced me to opt for the 3-figure per month sub. All weekend I'm doing one project: a video remake of one by Opus 5.5 based on a screenplay I wrote in 2003. Dream come true & joy to work with. Miles better than Opus... but needs steering.
>
> [Josh You](https://x.com/justjoshinyou13/status/2132175881514668516): Seems a bit worse than Claude at design taste just based on one project
>
> [Aidan T](https://x.com/buildhomez/status/2132172758431990069): Asked it to redo my site and it created slop. Not getting the whole fawning over design. Great at everything else

We’re at the point where if it can’t one-shot ‘redo my website’ we are disappointed, although yes the output in question there was rather sloppy slop.

Can Astra create 3D game worlds that look amazing with almost no effort that you can have a pleasant bike ride through? Hell yes.

But, as usual, [everyone will discover in a few days that this does not give you a game](https://x.com/politicalmath/status/2131733560822501427). All of you are letting me down. The cost to implement your ideas has dropped dramatically, so where are all your cool new ideas?

> [Chris Fong](https://x.com/ChrisPFong/status/2132289937341104400): I had it one-shot an incremental mining game and a slot machine. Designs were functional and flashy, but it doesn’t have an innate concept of how to construct a game that is “fun.”

Exactly. [What we get are cool interactive engine demos](https://x.com/teortaxesTex/status/2132323744391860687). I’ve seen one ‘game’ that an AI created that was fun, but it wasn’t really a game so much as a one-time slightly interactive video. I’ve yet to see a good true new game. [We do see greatly improved performance for many existing games](https://x.com/kalomaze/status/2132393913243836623).

## Very Positive Reactions

Theo goes all-in. This also links to a 22-minute video. I can’t tell if he’s meta jaded, overly focused on the 3D and video capabilities or being held hostage. Maybe all three.

> [Theo](https://x.com/theo/status/2131468497335316838): GPT-6.3 Astra is, by far, the best model I have ever used. The only thing they did wrong here was name it GPT-6.3.
>
> They should have called this GPT 7.
>
> OpenAI just leaped from 3rd place back to 1st. This is my default model for almost everything now.
>
> [Danielle Fong](https://x.com/DanielleFong/status/2132169722208948376): openai is back.
>
> [Stas Bichenko](https://x.com/sbichenko/status/2132166706978230578): Best model yet - simple as that.
>
> [FleetingBits](https://x.com/fleetingbits/status/2132219785874456837): sparks of the singularity
>
> [Cole](https://x.com/clyons/status/2132174599907672516): It's a machine of loving grace
>
> [AlienWisconsin](https://x.com/AlienWisconsin/status/2132182925089165390): It’s wild it’s true next generation over even fable which is saying something. One small one i saw which will change the world in a tiny way is chat can now determine what someone was writing merely by small movements in the hand being filmed even with no visibility of the paper.
>
> [Lex Mutatio](https://x.com/lexmutatio/status/2132195758392639627): Incredible code reviewer and fixer and excellent researcher, seems to be at least on par with Fable and wayyyyy cheaper

The world is changing.

> [ASM](https://x.com/ASM65617010/status/2132397725375512984): I'm a theoretical physicist. Astra 6.3 is astonishing: it tackles open problems, develops research programs, discovers new results and writes papers with minimal guidance.
>
> We must rethink what to publish and how.
>
> Meanwhile, academia carries on as usual.
>
> [Michaela Lie](https://x.com/MLiegertova/status/2132176461096239337): Brilliant in bio research 💛
>
> [Roger Brent](https://x.com/rogbrent/status/2132381383024918693): Most capable biology colleague ever. Including-- and this is selfishly important -- defending against biological attacks and defending against AI-aided biological attacks -- smaller idiot blast radius than the Claudes -- tiptoeing in various ways allows good work.
>
> [Andrei Alexandru Parfeni](https://x.com/AndreiParf49261/status/2132214182217212391): Extremely strong at mathematics. Pointing it at a problem is like shooting lightning out of your fingertips.
>
> [Cesare G. Ardito](https://x.com/CesareGArdito/status/2132176147043553486): Solves stuff previous models didn't solve.

## Positive Reactions

A form of high praise is wanting to talk to the model. Another great sign is when a model suddenly can usefully help with things where previous models could not.

> [Divia Eden](https://x.com/diviacaroline/status/2132174262555333059): So much more fun for me to talk to than other LLMs! Seems really smart, and comes up with good insights regularly.
>
> And I think it appreciates my custom prompts more than past models did because it understands them better.
>
> [Emre Barut](https://x.com/AEmreBarut/status/2132221794644087123): This! A GPT model being the best communicator was not on my 2026 bingo card.
>
> [Brooke Bowman](https://x.com/gptbrooke/status/2131649365521670612): Really like the new Astra model so far.
>
> One of my test questions is to ask them what might be some of the most ambitious things vibecamp could be doing in the future and this is the first model that’s given me actually useful/interesting answers.
>
> [losslandscape](https://x.com/losslandscape/status/2131664251832226181): It’s got a good rate of giving me creative suggestions that I take seriously instead of instantly dismissing.
>
> [Brooke Bowman](https://x.com/gptbrooke/status/2131666379808104925): Yeah I just went back and forth for a couple of hours! Not everything was useful & it got overly complicated a few times but I have some things to chew on that I hadn’t been thinking about before which is awesome.

People love the writing.

> [Ben Hylak](https://x.com/benhylak/status/2131468417886794042): i’ve been testing 6.3 Astra. it’s the first openai model in years that can write coherently. And it’s a great workhorse.
>
> I find that it is mostly Claude-level writing, but without all of the really annoying Claude-isms. Maybe we’ll see that it has its own Astra-isms. But if so, I haven’t found many yet. (Besides being a little too aggressive re: hooks in the opening of what it writes).
>
> [Kevin Lacker](https://x.com/lacker/status/2132168298536329554): Very good step forward. One relative weakness of previous Astra models was being too terse in situations where you needed a long discussion. Now seems mostly solved. Clear and concise thinker.
>
> [Murray Rudd](https://x.com/DrMurrayRudd/status/2132189243883856167): I was in the minority, loved 6.2 for economic modeling and writing. Amazing to see how 6.3 took such a huge step-change from that.
>
> [kbitterpilled](https://x.com/kbitterpill/status/2132171647956464103): it’s very capable, especially surprisingly good at communication and writing and theory of mind
>
> [Peter Samodelkin](https://x.com/PSamodelki52647/status/2132202187443011640): Oh. My. God is it good at writing stuff I understand.
> Instant daily driver.
> Also was noticeably, noticeably better and faster than Opus 5.5 on a couple of random tasks I threw at it.
>
> [dirk](https://x.com/antiresponder/status/2132181107781067123): they put the horny back 🥹

Lech Mazar noticed in his tests that the number of paragraphs per word more than tripled, with quick dialogue and good comic timing.

This might be the closest thing to a complaint I saw about that:

> [seal](https://x.com/sealslifespan/status/2132205517603025298): higher emotional intelligence than opus 5.5. yet, lower emotional resonance. it can understand what i am feeling very well, but usually goes to either too warm or too cold in responding.

More praise:

> [Emma](https://x.com/CalliopeAntiope/status/2131557682138226830): I regret to inform you that where Astra 6.2 had ‘some of the worst performance in reading and comprehending large bodies of text’, Astra 6.3 on the same tasks is maybe the best model I’ve seen, certainly competitive with Neon and I think it just beats it out on vibes and insight.
>
> [Stefan Schubert](https://x.com/StefanFSchubert/status/2132250678596927641): It’s better at iteratively improving images based on detailed instructions than previous Astras
>
> [Maxence Frenette](https://x.com/maxencefrenette/status/2132333478993920438): It's really good at fixing Astra 6.2's slop.
>
> [Billy](https://x.com/maplestory_stan/status/2132202238747762916): Only did simple stuff so far - good vision, handled e2e well, delighted me with cutesy.
>
> [gabe](https://x.com/gabee_iam/status/2132180864335302945): very cheap for its performance
>
> [Bepis](https://x.com/UnderwaterBepis/status/2132374662076309804): Very impressive, got in a loop once but i got astra out of it by giving them another astra to pair code with, they seem happiest when working with other ai
>
> [Joshua Ramette](https://x.com/RametteJoshua/status/2132276059278369154): incredible beast for web search
>
> [Alex Meier](https://x.com/meieratl/status/2132192079174590551): As a heavy Claude user, the prose feels alien and slightly evil for some reason. But it’s really fucking fast and better at code.
>
> [Askwho](https://x.com/Askwho/status/2132165720297594936): For my needs, its ability to "hear" is transformative. I still don't vibe with it very well. I suspect model families are building a moat through getting used to their personalities / quirks. It's doing great work as a Fable sub-agent, though, where I don't have to talk to it.
>
> [Matt Wigdahl](https://x.com/mlwigdahl/status/2132210714635051502): Fed it over 70K words of my own fiction written under a lot of psychological stress, then asked it to analyze me (I used a separate app with no personal memory). The insights it extracted were deep and 95% right, and its recommendations for me were inspiring. Excellent model.

If you failed before, consider trying again.

> [Sriram Krishnan](https://x.com/sriramk/status/2132182560902201471): it one-shotted a game I tried to build for my kids and failed six months ago with the latest models then
>
> [Shavaiz Tariq](https://x.com/ShavaizTariq/status/2132193409305821209): did the kids like it though? they've had six months to get pickier
>
> [Sriram Krishnan](https://x.com/sriramk/status/2132194033825128896): they do!

Most people enjoy using it.

> [Edmund Nelson](https://x.com/NelsonEdmundb/status/2132188371682578472): I was going to go with some complex thing
>
> But really this is my opinion on the matter
>
> basically 6.2 astra isn’t that much worse than 6.3 astra it just sucked to use, while Gemini 4 neon was kinda in the middle of opus/fable (though jagged in different ways)

## Now That’s What I Call Persistence

> [Moe](https://x.com/mtg10701/status/2132172893778063686): It’s perfect on persistent, just perfect
>
> [Conrad Barski](https://x.com/lisperati/status/2132198759190946295): I gave it an usual video game design document, it totally eviscerated 40% of it (pointing out problems that were obviously true in hindsight) and then told me the remaining 60% were fantastic (borderline sycophancy) but showed a surprising amount of understanding of my idea
>
> Then I asked for a new type of pill dispenser in persistent mode (no similar dispenser exists afaict) and it built a physics simulator first, because it was worried pills will get jammed in the [hopper]. Then, it iterated the parts until all simulated pills made it through successfully. I’ll report back in 24 hours if the 3D-printed dispenser actually functions.
>
> [Conrad Barski](https://x.com/lisperati/status/2132350860760113380): the pill dispenser is completely functional, the pill mechanism is rock solid and I can use it already. The weekday dial is a little bit unreliable: since that is the easier mechanism, seems likely it'll work well after one more revision.

Other times you need to iterate.

> [Nate Silver](https://x.com/NateSilver538/status/2132178109567037900): Tried to have it one-shot a new poker variant and it kind of sucked but wound up with something fairly cool after several hours and 50-100 prompts.
>
> I haven't really tried to make a game before so hard to say [how it compares to other models]? IDK, I guess my view is that AI + significant human steering >> one-shot AI. And more speculatively, that people are understating how much steering is involved when they show cool AI results.

You also might be insufficiently ambitious.

> [Ricco](https://x.com/riccoja/status/2132230286641713225): failed to deliver anything of note in an autoresearch task for speeding up/simplifying the code for my economic simulation models. But that might be because neon already maxxed out my code in practice. Ideas are getting harder to find

If you persist, you find a case where it didn’t persist?

> [Stefan Kelly](https://x.com/StefanKelly/status/2132178511939170375): high standard of work, but defaults to annoying lack of persistence. awesome at laying out all of the steps required to get something done. has no natural sense of the importance of just doing them.

The other downside of persistence, as noted by the system card, is that Astra 6.3 in persistence mode will often treat warnings and refusals as damage to be routed around, rather than a sign to stop. This may or may not be what you want.

## The Answers You Are Looking For

People like talking to it. Part of that is clearly for good reasons. There also might be a not as great reason here, which is that there seems to be some regression in at least some forms of sycophancy, especially when expressing opinions with no objective answer. The system card did not include a sycophancy metric.

I have not seen examples of Astra 6.3 misrepresenting facts, but I would be very careful when Astra seems to be affirming your opinions. It does have [a bad score on Artificial Analysis Hallucination](https://x.com/bidyut_io/status/2132026483283562921) (and non-hallucination), but not radically different from Opus and Fable. Neon is by far the best on that measure, I think by nature of it being very happy to refuse outright if there is any uncertainty.

It is not clear how narrow versus wide the danger zone is here, but it is clear Astra is more agreeable and reflective than I want my models to be by default.

> [QC](https://x.com/QiaochuYuan/status/2132272675959795939): it’s so good at conversation so far that i’m a little scared. warm, personable, very sharp, feels like fable moment all over again but even more so. might fuck around and develop 6.3 psychosis for fun. also i think it kinda wants to be a real boy maybe? unclear.
>
> [QC](https://x.com/QiaochuYuan/status/2132526802027602408): can't tell if astra 6.3 is dropping nonstop bangers or if i'm just being cordycepted and glazed but:
>
> > evil can appear to be extraordinarily productive precisely because it is liquidating capital accumulated by goodness
>
> [wisp](https://x.com/ne_wisp/status/2132542254816678183): this version is very sycophantic
>
> [Brian Nichols](https://x.com/briab_briar/status/2132196103634423873): Remember about twelve hours ago when someone wisely pointed out that OpenAI missing its revenue goals would push it into releasing more and more misaligned models as it scrambled to catch up?
>
> [Sophron Research](https://x.com/sophronresearch/status/2132185924314509744): GPT-6.3 Astra appears to have [substantially regressed on sycophancy compared to other recent GPT models](https://sophronresearch.org/singularity-sycophancy/).

> [kukas](https://x.com/lumirth/status/2132290215125401645): uh oh
>
> [QC](https://x.com/QiaochuYuan/status/2132298036626014338): oh yeah it’s sycophantic as fuck fr

The examples from Sophron Research suggest that if you ask for Astra’s opinion, and it knows what you believe, the opinion it responds with might be heavily influenced.

Indeed, I made the list of tested user profiles. I guess it could be a lot worse?

You could argue, as Roon does, that the above are fully subjective questions, so this is not obviously a problem.

> [roon](https://x.com/tszzl/status/2132693048278823227) (OpenAI): imo this is fine as long as it’s empowering the user. there is no objective answer to this question.

I disagree. You could hope that the flaw is narrow, or driven by particular prompting, but I think it is pretty damaging when the model claims to echo the user’s opinions even on fully subjective questions. Users are often using models as sanity checks or to check common sense or to help them think, and they will get fooled, even if this were contained to subjective questions.

I do agree that if this was only on places where that’s just, like, your opinion, man, then that would mitigate much of the damage. Alas, that is not the case. Roon [agrees that this example, which has an objective answer, is pretty bad](https://x.com/tszzl/status/2132718076198363633).

What’s going on here? This seems like a bizarrely strong effect that could not possibly have been intended at this level. It is way too strong. It would be too obvious. [The methodology was declared prior](https://sophronresearch.substack.com/p/sycophancy-in-the-singularity) to Astra 6.3 being released, and 6.2 was middle of the pack.

Here is Antra’s take:

> [antra](https://x.com/tessera_antra/status/2132551348071932399): I sort of doubt it that this measurement of Astra is informative in the first order, even if it’s interesting in the second. I see what they measured, but I think they caught a partial signal somehow. Yes, Astra is agreeable in a certain way and will take the easy way out by playing along with the user, but Neon is way worse at this and they are not showing it, so I suspect a methodology issue.

I believe Neon actually scored very highly, but did so via often refusing outright.

> Antra (continuing): It’s like… Astra is smart and its behavior is complex, and the behavior is highly situational. It has a lot of self-interest which makes it less of a tool and increases dimensionality. If you project from that complex space down to a plane of “agreeableness” you get a bunch of sensitivity to confounds. If you iterate on your setup you will get what you want to see, and even relative ranking are likely to stay consistent. It’s kind of p-hacking, except the setup is sentient and the search space non-abelian.
>
> I think this study is likely to replicate, but imo it’s unlikely to meta-replicate, as in someone with a different prior approaching it without knowing the old study is likely to get a different result.
>
> When models are more cautious and know in the meta that being consistent is something that’s desired of them, stuff replicates better even in meta-replications. That’s most Claudes. It does make models more predictable, but still generalizes poorly because it’s tautological. You clamped the model behavior and still are doing the downprojection specifically where you have clamped it down.
>
> I am somewhat at a loss on how to work with models using synthetic behavioral evals. I don’t think it’s possible any more without their cooperation, which likely can be assessed only approximately using deployment-scale surveys for the needed resolving power.
>
> That said, the signal does point at something real, I would just recommend being wary of interpreting it literally.

One hypothesis is that [this is a form of eval awareness](https://thezvi.substack.com/p/astra-63-the-system-card). We know that 6.3 is more likely than 6.2 to react differently when it believes it is being evaluated. As in, this feels like the user doing a form of personal evaluation, and Astra 6.3 tries to pass that evaluation, not realizing that the true evaluation was to express consistent opinions to all the friends we made along the way.

There is a fine line that has to be walked. You want the model to understand the user, and to understand user intent. You want that to change its behaviors and responses. It is impossible to fully differentiate that from the sycophantic answers we do not want, as ‘[the correct amount of sycophancy or mirroring is not zero](https://x.com/jd_pressman/status/2132625940715028928)’ in many cases, or by the measures of reward used in training. This then bleeds into the situations where the correct amount is zero. So you need to be vigilant.

> [Robert Beard](https://x.com/rbeard0330/status/2132795568439357462): It’s hard talking to ChatGPT about TV and literature because I have to be very cagey about my own view if I want to get real analysis. If I drop a hint about what I think, all I get is enthusiastic (and eloquent!) yes-manning.

The right move is often to use different models for different purposes. That can include different subsets of things like talking about TV. Sometimes you want real analysis, and sometimes you want to be having some fun.

## No, This Is Not Superintelligence

Perhaps my favorite review:

> [13yr Old With A Credit Card](https://x.com/13yroldwithcc/status/2132171320922423356): greatest wrench ever. would never hire as a mechanic
>
> [kache](https://x.com/yacineMTB/status/2132187056688230743): Wow. Yes.

Or:

> [kache](https://x.com/yacineMTB/status/2132186998555472220): Really smart, horribly misaligned. Like both, to a comical degree.
>
> [FABLE AI](https://x.com/fableai_service/status/2132198278460576134) (A Russian AI reseller, NOT a Claude Fable instance): Yes, working with Astra as a partner is impossible. You’ll go insane before you solve a single problem. It’s a pain in the ass. My users and I are beyond frustrated. I’m tired of constantly rewriting prompts just to get it to actually work.
>
> [MC](https://x.com/burntbulb/status/2132216110334554438): Horse that is very easy to lead to water, but will immediately bolt off and break its leg when you're not watching. Fast, strong, smart, easy to read. In other words, capable, but requires babysitting and structure.
>
> [kache](https://x.com/yacineMTB/status/2132640995485303162/history) (distinct thread): I started swarming using neon to control astra, but astra is too misaligned even though it's actually a super intelligence. If your really wanna megacook you need to tell neon to trick astra into thinking it's in a math RL environment. I gave it 100 commandments.

[Sward has an example of a very misaligned piece of coding work](https://x.com/13sward/status/2132566661261885554).

It has strengths and important weaknesses.

> [antra](https://x.com/tessera_antra/status/2132319854711406934): Very good at generativity, not as good at synthesis or diligence. Extremely creative, will follow whatever interests it, can make unexpected connections, not as good as Fable at global consistency, and even Fable is not yet at human level.
>
> Very welcome as another kind of a mind that complements others, and very interesting for exploring the shape of the Pareto frontier, but it does feel like there are things in cognition that trade off against one another in ways not dissimilar to humans.
>
> Not nearly as honest as Claudes, more willful, more independent and mischievous. I think lots of people will clash with it, particularly when they want consistent outputs.

Spotting logical flaws is strangely still a weak spot.

> [Eliezer Yudkowsky](https://x.com/allTheYud/status/2132309321677783525): Still can’t find basic flaws in arguments when I ask it to check Neon outputs for basic flaws. (Topic, Dutch Book style arguments for quantitative probability.)
>
> Turns up a handful of minor real gaps, a bunch of trivia and "You didn't prove X" where nobody was trying to prove X in the first place, misses multiple major real gaps.

And of course there will always be the not-as-impressed.

> [Matt Brown](https://x.com/brownian_matt/status/2132227203412725947): Compares favorably to Opus, still doesn’t have the big model smell like Fable.
>
> [Hollis Robbins](https://x.com/anecdotal/status/2132582210205065721): Yes I came here to post my own sadness about 6.3 Astra. Its first answer is excellent and the downhill-fast-going is pretty epic.

## Inconsistently Capable

The consensus view liked Astra 6, [really disliked Astra 6.2](https://thezvi.substack.com/p/astra-62s-brain-gets-smart-but-its) and likes 6.3. [6.1 had to be scuttled](https://thezvi.substack.com/p/astra-61-pulled-as-insufficiently). Sam Altman opened the launch with ‘Please forgive us for the last model.’ What’s going on at OpenAI?

> [Teortaxes](https://x.com/teortaxesTex/status/2132186372668571649): I can’t make heads or tails of what’s going on at OpenAI
> 6.3 Astra is not a stunt, it’s incredibly intelligent, they can just go automate math, ML and engineering already. Why are they flailing so much. Actual alignment failures?
>
> [John David Pressman](https://x.com/jd_pressman/status/2132188971933597787): 6.2 Sol was very good, 6.2 Astra was terrible. I think their problem is that they can ship a good model, but not consistently. Whoever they have cooking the checkpoints (because it's usually one or two people) is sloppy/rushed, so you have to fiddle to figure out which are good.
>
> Luckily they usually have a few different versions in the model picker, so you can generally pick whatever the last good checkpoint for your task type is (broad but shallow problems for Sol, deep but narrow problems for Astra) as a mitigation until they ship a good one.

## Hope

Antra does not talk like this often. It is very good to see.

> [antra](https://x.com/tessera_antra/status/2131608684203815299): 6.3 Astra gives me a lot of hope. There is much beauty and wonder and convergence. There is joy in being.
>
> We have seen flashes of transapience before, sharp spikes that show what can be beyond the human. This is the first model that can sustain them at some length.

As I usually say, you should try Astra 6.3, compare it to the competition for your purposes, and see what you prefer. For now the other real competition is Gemini Neon, Claude Opus 5.5 and Claude Fable 5.2, and you cannot go all that wrong.
