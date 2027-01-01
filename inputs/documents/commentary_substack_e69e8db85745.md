---
url: https://thezvi.substack.com/p/ai-makes-breakthroughs-in-cryptography
published: 2026-12-05T13:05:19.033000+00:00
source: substack
domain: commentary
license: https://thezvi.substack.com/about
authors: Zvi Mowshowitz
---

# AI Makes Breakthroughs in Cryptography

For a while [there were rumors that AI companies are sitting on discoveries](https://x.com/peterwildeford/status/2126733287628697694) that could compromise encryption in various ways.

Then it turned out these were more than rumors. Our systems are less secure than we expected, and will remain secure for less time than we expected.

[The NSA has issued an advisory](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/), and there was a [joint warning statement](https://www.nytimes.com/2026/12/03/us/cybersecurity-encryption-ai-nsa.html) from most of our top corporations and AI labs to urge everyone to migrate to post-quantum cryptography. [We now know](https://www.ft.com/content/319cf763-44ce-4597-bfd6-518d73038f39?syn-25a6b1a6=1) [these warnings](https://www.theinformation.com/briefings/private-openai-anthropic-findings-sparked-nsas-cryptography-alarm-report-says?rc=tv1dv6) were triggered by non-public advancements found by both OpenAI and Anthropic, that are distinct from the original Anthropic papers that has now been released. People now claim the coverage was overblown.

There were also a bunch of unfounded rumors. There always are. Even in hindsight a lot of the early talk [looks like a misinterpretation of Scott Aaronson](https://x.com/allTheYud/status/2126915460788899856), [from when he was saying](https://scottaaronson.blog/?p=10379) that labs were almost certainly ‘sitting on one or more bombshells’ and predicted ‘some of those algorithms will break currently deployed cryptosystems.’ One can imagine why this created some panic.

There were those throwing around the word ‘cracked.’ That is not, to the best of our understanding, the case.

This is an illustration that AI will figure things out, in ways you did not anticipate, and that will give it capabilities you did not expect, along with the ones you do expect. When that happens you and the world will act and feel a certain way, as long as you remain alive to do so.

I urge you, as Eliezer Yudkowsky did about AI proving the Riemann Hypothesis: Attempt to feel now, how you will feel then.

## Table of Contents

1.  [The Timeline.](https://thezvi.substack.com/i/227668894/the-timeline)

2.  [Here Is Some Direct Communication.](https://thezvi.substack.com/i/227668894/here-is-some-direct-communication)

3.  [The Joint Statement.](https://thezvi.substack.com/i/227668894/the-joint-statement)

4.  [What Could We Conclude From That?](https://thezvi.substack.com/i/227668894/what-could-we-conclude-from-that)

5.  [The Second Best Time to Migrate Your Systems.](https://thezvi.substack.com/i/227668894/the-second-best-time-to-migrate-your-systems)

6.  [The Internet Dislikes the Vaguepost Kings.](https://thezvi.substack.com/i/227668894/the-internet-dislikes-the-vaguepost-kings)

7.  [All Hail the Vaguepost Kings.](https://thezvi.substack.com/i/227668894/all-hail-the-vaguepost-kings)

8.  [Okay Yes I Agree All of This Was Not Ideal Communication.](https://thezvi.substack.com/i/227668894/okay-yes-i-agree-all-of-this-was-not-ideal-communication)

9.  [Perhaps You Would Have Preferred This Communication Style?](https://thezvi.substack.com/i/227668894/perhaps-you-would-have-preferred-this-communication-style)

10. [Taking Action.](https://thezvi.substack.com/i/227668894/taking-action)

11. [What Dominoes Are Up Next?](https://thezvi.substack.com/i/227668894/what-dominoes-are-up-next)

12. [This Day Was Always Going to Come.](https://thezvi.substack.com/i/227668894/this-day-was-always-going-to-come)

13. [Okay, Our Three Weapons.](https://thezvi.substack.com/i/227668894/okay-our-three-weapons)

14. [SUDRA.](https://thezvi.substack.com/i/227668894/sudra)

15. [We Continue.](https://thezvi.substack.com/i/227668894/we-continue)

## The Timeline

Here is the order of the key events:

1.  Wednesday, November 25: [Scott Aaronson posts that he is virtually certain](https://scottaaronson.blog/?p=10379) the labs are sitting on cryptographic bombshells.

2.  Saturday, November 28: Speculation has been running rampant. Peter Wildeford tweets ‘still an ‘if’’ about the whole thing.

3.  Sunday, November 29: Charles Hoskinson, saying he has been briefed on Anthropic’s paper, [posts the paper’s title as an unsalted hash](https://x.com/IOHK_Charles/status/2127217335815778703).

4.  Monday, November 30, 7:10am: [The hash is reversed, revealing the title](https://x.com/_mixy1/status/2127374724791697629).

5.  Monday, November 30, 6pm: [Anthropic posts a thread on the papers.](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf) [CIRG’s statement comes out saying no short term danger.](https://cirg.org/statements/1/?dedupe)

6.  Wednesday, December 2, by 12:35pm: [The NSA advisory and ONCD/NSA/CISA joint statements go out.](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)

7.  Wednesday, December 2, evening: [Filippo posts their analysis of the situation.](https://words.filippo.io/nsa-advisory/) [Vitalik criticizes the communications.](https://thezvi.substack.com/i/219418117/cracking-the-code)

8.  Wednesday, December 2, 10:23pm: [Cloudflare posts the joint industry statement](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography). Cloudflare CEO Prince warns: Do not ignore this, and offers additional details.

9.  Thursday, December 3, 12:18am: Elon Musk warns us. Various groups put out statements and plans.

10. Thursday, December 3: [Google and Mozilla announce migration away from P-256.](https://www.theregister.com/security/2026/12/04/google-mozilla-kicking-out-p-256-in-wake-of-mystery-cryptographic-algo-weakness/5314707)

11. Friday, December 4, 5:19am: Elon Musk says ‘no immediate risk.’

12. Friday, December 4: [Martin Shkreli trolls](https://x.com/MartinShkreli/status/2128941103760220336) the internet claiming there is a proof of P=BQP, forcing [OpenAI’s Mark Chen to flat out deny this](https://x.com/markchen90/status/2129032404861907422).

## Here Is Some Direct Communication

> [Anthropic](https://x.com/AnthropicAI/status/2127538548119339339) (November 30, 6:01pm): Today, we released a set of theoretical papers on lattice cryptography—a method of protecting data with extremely complex encryption, using math problems thought to be unsolvable even by quantum computers. This is part of our ongoing work on evaluating our models and on making cryptographic security harder to attack.
>
> The results do not have practical, real-world consequences for today’s security systems. The main result from one paper is an algorithm that, in theory, solves some of the math problems behind two “post-quantum” standards (ML-KEM and ML-DSA) on quantum computers asymptotically faster than previously-known methods. But it does so only for very large key sizes (much larger than are used in reality; key size is the length of the data string used when protecting or verifying information).
>
> For real-world key sizes, the method is still dramatically slower than the methods that already exist. We tested whether it could be extended to pose a practical threat to widely-deployed security schemes—it could not. We still believe that ML-KEM and ML-DSA are two of the strongest public key algorithms available. These results do, however, lower our long-term confidence in structured lattices, on which both schemes rely; we see the results as a limited signal that weaknesses in structured lattices could be found in the future. Notably, though, the other three papers we’re releasing today raise our overall confidence in unstructured lattices.
>
> We shared these results, which were found using unreleased Claude models, in draft form with [a group of outside cryptographers](https://www.axios.com/2026/12/01/ai-anthropic-encryption-quantum-agility) and the US government. The group’s statement is available at the link below. We are now publishing the most impactful full papers and proofs so that others can test the work, find its limits, and use it to guide stronger standards. [We recommend continuing the transition to post-quantum cryptography](https://thezvi.substack.com/i/215069413/cyber-lack-of-security), using hybrid setups and agile systems that can be switched quickly if flaws are found in any given method.
>
> The statement can be found [here](https://cirg.org/statements/1/).
>
> All four papers are available [here](https://github.com/anthropics/formal-math/tree/main/lattices).

[Okay, but what are the actual implications](https://www.technologyreview.com/2026/12/01/1150237/anthropics-bombshell-cryptography-breakthrough-is-kind-of-fine-actually/) of that early breakthrough in particular?

> Cryptography Incident Review Group ([CIRG.org](https://cirg.org/statements/1/)), a group of 20+ cryptographers formed that weekend: Anthropic’s most prominent claim is a *quantum, quasi-polynomial-time* algorithm for attacking certain module-lattice problems, including some versions of Ring- and Module-LWE.[¹](https://cirg.org/statements/1/#fn1) This is discussed below.
>
> By contrast, Anthropic said it found no improvement in *classical* (non-quantum) attacks on any mainstream lattice cryptosystems of either flavor, or in quantum attacks on the *unstructured* ones. Moreover, other findings in its report strengthen the theoretical foundation for cryptography based on unstructured lattices. We view this as meaningful evidence in support of the post-quantum security of mainstream unstructured-lattice systems.
>
> … Recommendations.
>
> We recommend continuing the transition to post-quantum cryptography. At present, the reported attack falls far short of compromising the current NIST standards, and delaying the transition would prolong reliance on existing systems that can be broken with far fewer quantum resources than this new attack requires. Researchers should continue to assess whether these or other techniques could threaten the standards’ intended security.
>
> We recommend that those adopting the current NIST standards choose the highest security level each application can support. We also encourage hybrids that combine schemes based on different mathematical foundations, and we recommend designing agile systems so that individual schemes can be replaced quickly if the need arises.
>
> To provide a wider choice of alternatives, we strongly recommend that NIST and other bodies prioritize standardizing additional public-key cryptosystems based on diverse designs, even at some cost in efficiency.
>
> Finally, we urge frontier AI labs to work with the cryptographic community to assess the systems we rely on today and those we may rely on tomorrow, and to share their findings — including what they tried, which systems resisted attack, and how much effort they devoted to each. This collaboration should be part of a broader investment in cryptanalysis and in the design of more resilient cryptographic systems.

Nic Carter, posting before the full papers were out, read this as pointing towards lattice-based algorithms being more vulnerable than we expected and thus we will need to use hash-based ones instead, which sucks because they are large and annoying. This is not what the papers, CIRG or the NSA are saying, but I want to offer both takes, and it is possible lattices could take more hits soon, as could anything else.

> [Nic Carter](https://x.com/nic_carter/status/2127460695155343640): my quick take on this
>
> there were two main families of post quantum algorithms:
>
> lattice-based (smaller, generally more efficient (though less efficient than ECC), less battle-tested) (”MLDSA” “FNDSA” “MLKEM” “falcon” “dilithium”)
>
> and hash-based (much larger, more cumbersome, annoying, but considered fairly ironclad against both Quantum and Classical attacks) (”SLHDSA” “SHINCS” “SHRINCS”)
>
> both are more cumbersome and larger than ECDSA signatures, but hash-based like SPHINCS+ much more so. hence why no one wanted to use hash-based signatures. they are huge.
>
> NIST has standardized both as candidate post-quantum algorithms, along with other approaches.
>
> the rumored announced break by Anthropic is a **quantum, not classical** algorithm which undermines the math behind the major lattice-based signature schemes.
>
> … it doesn’t appear that this is a catastrophic break, but it looks like there was a material speedup found (running on a quantum computer). this means that post-quantum roadmaps will move away from lattice based signature schemes.
>
> this is a big deal, because the world is in the middle of a post-quantum transition, and lattice based schemes like Falcon and Dilithium were in many settings the preferred successors to ECDSA.

What did many people do? Get mad that Anthropic kept this information secret for some period of time in order to figure out what to do with it, effectively blaming Anthropic for the way it was covered by others, and [assuming that because this particular thing was short-term harmless](https://thezvi.substack.com/i/219418117/cracking-the-code) that nothing was going on. That assumption was wrong.

> [Elliot Glazer](https://x.com/ElliotGlazer/status/2127395591546429725): “Quasi-polynomial quantum algorithms for integral lattices and module lattices of small rank over power-of-two cyclotomic rings” didn’t need this failed attempt at “responsible disclosure.”
>
> Anthropic and everyone who kept this secret for weeks caused unnecessary panic. Shameful.

People were always going to complain that people might warn them about things or be worried things might go wrong, right up until things actually go massively wrong, and probably still keep doing that afterwards anyway.

Anthropic tried actually describing and releasing some of the things, where the things in question did not pose short term practical risks, after they took the time to brief those who needed to be briefed first.

[That disclosure](https://bleepingcomputer.com/news/security/anthropic-cryptography-disclosure-draws-backlash-after-rsa-panic) did not go great.

[This is after a prior months-old incident](https://www.anthropic.com/news/discovering-cryptographic-weaknesses), where Anthropic’s methods of disclosure were seen as reckless [despite government and industry being alerted first](https://blog.cryptographyengineering.com/2026/07/29/some-notes-about-anthropics-new-results/), and I’ve seen claims that the security state got big mad about it. So that also did not go great.

[There is one group that has the guns](https://fortune.com/2026/12/02/days-after-anthropics-cryptography-breakthrough-the-nsa-urges-national-security-systems-to-speed-up-quantum-safe-upgrades/), is in charge of the internet not breaking and the state secrets, and wants it to be one way. Then there are those who are loud and prone to panic and want it to be another way. And the math doesn’t care about either group.

There really, really is no winning. There is only less losing.

But yeah, this being the big breakthrough might not have lasted even two days.

> [Riley Goodside](https://x.com/goodside/status/2128364240931008808): Did you really think quasi-polynomial quantum algorithms for integral lattices and module lattices of small rank over power-of-two cyclotomic rings were the end? Did you not expect AI to keep going?
>
> [alp](https://x.com/mottopanikeiku/status/2128719843008614435): this is so funny because people kept talking about canaries before hell breaks loose and then ignored all of them as nothingburgers
>
> [Riley Goodside](https://x.com/goodside/status/2128726764080033816): > “There’s no fire alarm for AGI”
> > 10,000 alarms go off simultaneously
>
> [David Manheim DC](https://x.com/davidmanheim/status/2128409704619483196): What did y'all think AGI meant? Vibes? Papers? Essays? Losers.
>
> [Cladach](https://x.com/Cladach_em/status/2128414880432808207): I expected it to keep going, a break of more than 12 hours would have been nice though. I guess that kind of dead time between breakthroughs is a thing of the past though.
>
> Imagine briefing yourself 10 years ago on what's happening though. 2016

## The Joint Statement

Well, that’s not ominous.

> *[A joint statement from Amazon](https://x.com/Cloudflare/status/2128329287031800088/history), Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, SpaceX and Oracle*:
>
> We strongly support the [guidance issued](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) [Post-Quantum Cryptography (PQC) standards](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards) and to accelerate the migration as soon as possible. We are working to support organizations and governments in implementing this change across the internet.
>
> [Thomas H. Ptacek](https://x.com/tqbf/status/2128333682893259207): Unlike the galactic lattice announcement from the other day, all the cryptographers I talk to are taking this one deadly seriously; not in a "OH SHIT OH SHIT OH SHIT" sense, but in a "the transition timelines have very definitely and abruptly changed" sense.
>
> [[Mathematician Sophie Schmieg](https://x.com/tqbf/status/2128334025320513536), who leads ISE Crypto at Google, fully endorses the statement.]
>
> [Heather Adkins](https://x.com/argvee/status/2128336298213859332) (VP Security, Google): The sooner organizations switch to post-quantum cryptography, the safer we’ll be. @Google has been championing this transition since 2015, and we support the NSA’s guidance. Staying ahead of future threats will take an industry-wide effort and we'll continue to do our part to help organizations with their transition.

No, seriously:

> [Matthew Prince](https://x.com/eastdakota/status/2128329678633287903) (CEO Cloudflare): Do not ignore this. Do not underestimate it. Yes, we were briefed on something. Yes, it’s a big deal. No, we can’t give you all the details yet. But it is urgent to move encrypted systems to post-quantum (maybe more appropriately called post-AI) standards.
>
> [Elon Musk](https://x.com/elonmusk/status/2128358091607642482): Very important to upgrade your cryptography. Older protocols are no longer secure.
>
> Leo Mata: So y’all did crack RSA 2048?
>
> Matthew Prince: There are things worse than that.
>
> Dwjorgeb: When will the rest of the mortals be briefed on what is happening? We also have systems to maintain, would be appreciated if we were told what is or isn’t affected.
>
> [Matthew Prince](https://x.com/eastdakota/status/2128333858798186982): Assume anything that uses RSA or Elliptic Curve cryptography.
>
> [signüll](https://x.com/signulll/status/2128362118718382204): this is not a responsible thing to post.
>
> [Matthew Prince](https://x.com/eastdakota/status/2128346213632348333) (CEO Cloudflare, [responding to a question about how paranoid](https://x.com/vaibhavgeek/status/2128345477976604814) to be about things like bank accounts): No. I think traditional banks will be ok. And wouldn't advise buying gold bars because they're heavy and awkward. But I don't hold any crypto currency currently.
>
> [Yo Shavit](https://x.com/yonashav/status/2128360050175480190) (OpenAI Foundation): the real internet was the friends we made along the way
>
> [Elon Musk](https://x.com/elonmusk/status/2128796425622552680): Regarding the increased cryptography security vulnerability due to AI/[AI], there is no immediate risk to your bank account or cryptocurrency
>
> [Pliny the Liberator](https://x.com/elder_plinius/status/2128805055599911358): tell that to my API bills!

The richest man in the world saying, right after Bitcoin hits a two-year low due to concerns about its security, that there is no ‘immediate’ risk to your bank account, is the kind of statement that does not always make you feel better.

Here is the joint ONCD/NSA/CISA statement, in the very different style of the current administration that is not primarily concerned with communicating the actual key information. This is a lot of words to say ‘there is no immediate threat and we told the companies to fix everything’:

> [NSA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/): The United States has long led the world in the development and deployment of advanced technologies, creating extraordinary prosperity and opportunity for the American people. Recent advancements in [Artificial] Intelligence [AI] are ushering in the most significant and rapid technological transformation since the Industrial Revolution.
>
> The Trump Administration is committed to continued U.S. leadership in emerging technologies, including [AI]. American leadership is not only essential to our continued prosperity and opportunity; it also is essential to the security of our digital infrastructure.
>
> **Cryptographic Capabilities of [AI] Frontier Models**
>
> The latest generation of [AI] models—so-called “frontier” models—developed by U.S. companies has demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics. These problem-solving capabilities have real implications for the digital security systems—often referred to as “cryptographic” systems—that secure our communications systems and other digital infrastructure.
>
> **Government-Industry Collaboration on Emerging Technologies and Cybersecurity**
>
> The U.S. government and our leading technology companies have long worked on, prepared for, and addressed the cybersecurity implications of emerging technologies, including those that pose risks to our cryptographic systems. As a result, the U.S. is the world leader in cybersecurity.
>
> For decades, U.S. companies and governmental entities have successfully combatted cybercriminals and nation-states that seek to do harm to the American people. Recently, American [AI] companies have disclosed discoveries that impact the security of some cryptography currently in use. Our current assessment, in consultation with these technology companies, is that recent [AI] advances do not present an immediate and widespread threat to that cryptography. However, with the rapid evolution of [AI] and the tremendous capabilities being developed, it is incumbent upon industry and the government to work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities, with the interests of the American people front of mind.
>
> **Increased Coordination and Commitment to Cybersecurity Across Industry and the Government**
>
> In June, President Trump signed [Executive Order 14412](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks) (“Securing the Nation Against Advanced Cryptographic Attacks”) to accelerate the nation’s transition to a post-quantum cryptography readiness posture. As [AI] capabilities have advanced, the Administration has further accelerated this effort to strengthen cryptographic protections through a coordinated, whole-of-government and whole-of-­industry approach.
>
> Central to these efforts is the unprecedented level of partnership and collaboration the Administration is building with America’s leading [AI] companies and the companies that provide our critical infrastructure. The Administration is bringing together [AI] developers, cloud service providers, semiconductor designers and manufacturers—the key components of the [AI] ecosystem—and our critical infrastructure providers to ensure that our digital ecosystems are hardened and modernized to address the inevitable widespread use of [AI] capabilities, including by cybercriminals and our adversaries.
>
> Our leading companies in technology, communications, financial services, energy, healthcare, and other critical sectors are a source of tremendous national pride and strength. They have the responsibility to provide safe, secure, and resilient services and solutions to their customers and the American people. The Administration is substantially increasing its engagement with these companies to support them, individually and collectively, in fulfilling their obligations to the American people. These efforts include ensuring that America’s critical infrastructure providers have the necessary information and capabilities to upgrade and secure their systems in this evolving environment.
>
> We look forward to continued partnership with Congress, industry, state and local governments, and the American people to ensure America leads in technology, prosperity, opportunity, and safety.

## What Could We Conclude From That?

I like this as a summary of the best-case scenario, where none of the hidden information makes it worse:

> [Andrew Curran](https://x.com/AndrewCurran_/status/2128589882834686053): ‘The discoveries signalled that the technology would come under threat from AI sooner than anticipated.’

How do you communicate this in a way that:

1.  Causes people to actually take notice.

2.  Causes people to not panic.

3.  Causes people to not get mad at you?

I do not know of such a method.

One can also ask: Sooner than anticipated by who? The people [who are still giving transition targets of 2031](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography) even now, as if the world will look then like it does now? Those who have not taken even the first AI pill, let alone the second or third ones, and think that nothing ever happens or has happened?

We get calls to ‘further accelerate’ transitions but no new official deadlines. The world remains insufficiently situationally aware.

## The Second Best Time to Migrate Your Systems

The breakthroughs Anthropic released are not the breakthroughs that caused the NSA to issue its alert. That refers to distinct breakthroughs, from both OpenAI and Anthropic.

> [Cristina Criddle and Stephen Morris](https://www.ft.com/content/319cf763-44ce-4597-bfd6-518d73038f39?syn-25a6b1a6=1) (FT): Anthropic on Monday [released papers](https://www.ft.com/content/525a1f3d-6348-4b15-8f0f-d36919c108e7) describing a theoretical method to weaken encryption using super-powerful quantum computers, which are years away from becoming available. But that research was not the trigger for the NSA alert.
>
> “That research was not a big deal, and it’s getting conflated with the more serious disclosures,” one person said.

Whatever else we know, we know that this is not a drill, although Qureshi’s guess below of P = BQP is inconsistent with the NSA advisory recommendations.

Haseeb’s wording below on what the NSA implied is a little unclear. The point is that if we are being told to move everyone to post-quantum cryptography immediately, something big happened, or is now thought to plausibly be happening soon.

> [Haseeb Qureshi](https://x.com/hosseeb/status/2128470941499810049): It’s now confirmed the NSA advisories are something new, unrelated to the structured lattices result. This is real.
>
> The urgency and broadness with which this is getting trumpeted makes me think this is a nonconstructive complexity theory result, like P = BQP, as opposed to a specific attack.
>
> If it were an attack against discrete logarithms, the easy immediate transition would be to RSA. If it were against RSA/factoring, the easy stopgap would be to elliptic curves. Moving EVERYONE to post-quantum cryptography immediately is very different from what the NSA advisory was implying, which suggests either there’s some faster way to build/simulate a quantum computer, or some more fundamental assumption behind classical public key cryptography was just shaken (perhaps in a way we don’t yet know how to exploit).
>
> For example, say we have some proof that Shor’s algorithm is *possible* on a classical computer, but no one knows how to practically do it yet. That would comport with this kind of communication.
>
> [Cloudflare’s transition timeline](https://blog.cloudflare.com/project-quantum-leap/) is over 2 quarters (full upgrade by Q2 2027) [up from a previous target of 2029]. They’ve clearly been briefed, so that’s probably the timeframe the rest of us should be thinking about.
>
> We’re clearly still far away from the engineering required to build a quantum computer, and we just had our mathematical confidence in structured lattices rattled by the Anthropic result. It all seems to imply that we need a lot more study of these algorithms. Why would they immediately then say, hey, get on structured lattices ASAP?
>
> Seems like we’re not going to have answers for now. This is clearly not a drill. Even if there is no practical attack today, with the rate AI is advancing mathematics, an attack will be imminent. The time for argument is over. It’s time to upgrade.

Several people I respect, including Patrick McKenzie, pointed to [Filippo Valsorda](https://words.filippo.io/nsa-advisory/) as an expert in what to do next.

The vagueposting is not, ultimately, all that vague if you are paying attention.

> [Patrick McKenzie](https://x.com/patio11/status/2128276673938309553): Without commenting on the cryptographic substance, I will say that one thing I think the post does well is reading bureaucratic subtext. That’s a core life skill for many people, and yet it is modeled as being difficult and the difficulty being important.
>
> I would like to observe that modern computer systems are close to preternaturally good at reading subtext, across a variety of domains. They will sometimes cough it up spontaneously and sometimes patiently wait to be asked.
>
> And so people who rely on in-the-clear communications being impenetrable to most readers are in for a very bad time.
>
> [Filippo Valsorda](https://words.filippo.io/nsa-advisory/):
>
> In this (hastily drafted, sorry) post I will try to help decipher them, because the message is pretty clear reading between the lines, and it is important and urgent. The audience is mostly other cryptography engineers or security practitioners. For everyone else: as usual, make sure you can update things.
>
> The summary is:
>
> 1.  256-bit elliptic curves (P-256 and Curve25519/X25519/Ed25519) are likely broken or significantly weaker than we thought;
>
> 2.  RSA and P-384 *might* be fine as an interim solution, but attacks only get better and quantum computers are still coming, so they can only be a stopgap;
>
> 3.  ML-DSA and ML-KEM are doing fine and it’s what we need to move to ASAP, much quicker than we had planned.
>
> … This is the top-level bit: move to PQC, now, much faster than you planned.
>
> When the NSA says PQC, they mean ML-DSA and ML-KEM. Their [CNSA 2.0 guidelines](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF) allow only ML-KEM and ML-DSA as general-purpose algorithms.
>
> … Again, you should *already* be on post-quantum key exchange (ML-KEM) everywhere, but if you aren’t, start there. Non-PQ connections (by and large secured by P-256 and X25519) might be retroactively compromised much sooner than anticipated.
>
> NSA: Frontier [AI] companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use. This threat, alongside the existing concerns about quantum computing, presents a significant threat to cryptographic systems protecting sensitive information.
>
> [Filippo Valsorda](https://words.filippo.io/nsa-advisory/): The news is specifically something disclosed by AI companies. This, to me, says this is a classical attack, because no quantum algorithm would “present a significant threat to cryptographic systems” without *also* a big progress in CRQC development, which is not mentioned anywhere.
>
> NSA: Record which algorithms each system uses for key establishment, signatures, and certificates, particularly checking for algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography).
>
> [Filippo Valsorda](https://words.filippo.io/nsa-advisory/): This is the most telling bit. It’s a list of bad things you need to inventory across key exchange and authentication.
>
> **They are** ***explicitly*** **calling out the P-256 elliptic curve (by exclusion), and Ed25519 (which is the only EdDSA in the NIST specifications) [note: Claude says this specific claim is wrong but that the conclusion is right].** This implicates X25519/Curve25519/Ed25519 along with P-256.
>
> **They are** ***not*** **calling out RSA.**
>
> **…** You should not delay the rollout of PQC, and if you can go to ML-DSA you should go to ML-DSA, but if that’s not an option, go to RSA 3072 or P-384, or if that’s not an option go to RSA 2048.
>
> Again, this is a “get off 256-bit elliptic curves” advisory.
>
> … They are saying there is no need to panic buy ammo (correct), and one could interpret *immediate and widespread* as “the attack is barely practical, so it will take some time and few organizations have the money to run it.” That is, the threat might be immediate but not widespread (because it requires a lot of resources at the moment) but might become widespread in the future (if the attack improves).

This is in contrast to the Twitter posts from the CEO of Cloudflare, which did effectively ‘call out’ RSA.

> Filippo: Everywhere I have the authority/responsibility, I am discussing how to
>
> 1.  drop 256-bit ECC key exchange ASAP (concretely, by moving to ML-KEM hybrids);
>
> 2.  prepare to require ML-DSA or RSA 3072/P-384 for auth (which is hard, because auth is secure only once you don’t have *any* vulnerable anchors);
>
> 3.  accelerate a full transition to ML-DSA and ML-KEM everywhere, prioritizing it over everything else in cryptography land (although RCEs might still matter more than cryptography);
>
> 4.  plan contingencies in case attacks against ECC and/or RSA get better or materialize over the next weeks and months.​

I am not a crypto expert, but this seems wise.

The generalization, that might sound unhelpful, is that you should presume that pretty much everything is more vulnerable than you expected, sooner than you expected.

## The Internet Dislikes the Vaguepost Kings

There was no method of disclosure that was not going to make people Big Mad.

That does not mean that we chose a good or even reasonable method of disclosure.

When you do not know the blast radius of either the technical situation, the social and economic consequences or both, a responsible decision is usually going to look unnecessary in hindsight. The potential downside of too much disclosure is very high, so you want your errors to be in the other direction.

Does vagueness and withholding of information also create forms of panic and impose its own costs? Absolutely. Authorities have to balance one against the other.

It is all well and good to say ‘proper open-science way’ until that properly opens people’s bank accounts, email inboxes and crypto wallets. Even if the risk of that is small, that can easily outweigh the costs of being a vaguepost king.

> [vitalik](https://x.com/VitalikButerin/status/2128284044098220408): I really think the last week of cryptography announcements would have gone much better if instead of the vagueposting we just got the results directly in a proper open-science way.
>
> (and if it’s “too dangerous to publish”, meaning it meets the criteria that if it were a software vuln would merit a responsible disclosure process, or it’s a close precursor to such a thing, at least just come out and say which algos are affected and by how much. But so far nothing we’ve seen has some *anywhere close* to that standard)
>
> The current approach is turning cryptography into a toxic social game where everyone is trying to suck up and work their way higher up the leak chain.
>
> We've all gone too far in letting scifi normalize stuff like "if aliens came of course the government should hide it, otherwise there would be MASS PANIC and CHAOS IN THE STREETS!!!1!11!1"
>
> No. If aliens come I want the government to just come out and tell me.

If the aliens come I do not know what the right strategy would be, but I do think ‘come out and tell me before we know anything or have gamed it out’ is unwise.

There is no ‘tell people what they need to know and have them not panic’ scenario in a situation like this, especially if you yourself are panicking and don’t know what the news means.

Vitalik’s technical ask does not seem feasible when done outright in isolation. In some sense every algorithm is impacted. In other senses, there are algorithms that are still fine but look somewhat easier, and if you name them as impacted people will panic, and if you don’t people will treat them as safe. And so on. An inventory list, as we did it, is a reasonable attempt to strike a balance.

That goes double if saying what the breakthroughs are accelerates the clock of when the breakthroughs get exploited. That is a reasonable baseline expectation.

I get that a lot of people on the internet are deeply selfish, childish, myopic and stupid, and are going to be big mad if they are warned about something today that doesn’t actually happen tomorrow. But no, [the choice of communication does not ‘deserve’ to ‘cause a historic industry backlash.](https://x.com/micsolana/status/2128494553120625110)’

This does deserve to cause an industry backlash, and may cause one, but that will be about the whole ‘you are putting our entire civilization and our very survival at risk’ thing, not the ‘you warned us not quite the exact right amount or way, about the fact that you were putting our entire civilization and our very survival at risk’ issue.

If you think ‘everyone would have handled this calmly and logically and not jumped to any conclusions if only there had been more open and clear communication’ you have never seen humans react to disclosures of similar information. People see the wrong word and then go nuts, no matter what you tell them.

It boggles my mind that you can say ‘well, I would not otherwise hate these companies building minds smarter than ours with no plans on how to handle the risks that come with that or how to align those minds, but when they vaguepost about cryptographic breakthroughs to try and not enable the bad guys that is where I draw the line.’

> [Mike Solana](https://x.com/micsolana/status/2128499651863293967): When people ask me why they shouldn’t hate these companies, genuinely what am I supposed to say? I can share thoughts I have myself about the technology, and how I think it might benefit us, and what is possible etc., but I am not in charge. They are. And this is how they act.

This is like saying ‘I would not hate the tobacco companies whose products are causing everyone to get cancer, except that they warned us that we might get cancer without giving us enough specifics, and no one I know about has cancer quite yet, and that was irresponsible.’

While others say ‘in fact smoking does not cause cancer, so I am very angry about these tobacco companies claiming that it does, this must be some marketing stunt.’

I don’t think many people actually believe that. I think people are going to get mad at anyone associated with the problem, or who interacts with the problem in a way that makes them responsible, and there is no winning.

## All Hail the Vaguepost Kings

There are also advantages to being a vaguepost king. People need to panic more.

No, seriously. People are displaying insufficient amounts of paranoia, worry and panic.

> [Mark Twain](https://www.goodreads.com/quotes/407467-i-once-sent-a-dozen-of-my-friends-a-telegram) (famously): I once sent a dozen of my friends a telegram saying ‘flee at once - all is discovered.’ They all left town immediately.

[As Eliezer Yudkowsky said about the Riemann Hypothesis](https://thezvi.substack.com/p/claude-and-levent-alpoge-prove-the), AI will be very good at anything you can definitely test. Cryptography counts. Anything that can be discovered by AI in these realms will be.

It would be good if you felt now, in advance, the way you are going to feel then, and reacted accordingly.

It would be good if you gamed out now, in advance, what might happen then, and reacted accordingly.

I want as many people as possible to see ‘AI might have broken something important to encryption’ and then ask themselves what that was. What that might be. What vulnerabilities might be exploited. What systems could need upgrading. What needs to be protected. What is safe and what is not. And what it might be, next time.

This includes ‘maybe continuing to build these AIs under these conditions is not the best idea, and if we are going to proceed we need to prepare for the next unexpected discovery that threatens everything.’

[One could also take the opposite tack,](https://x.com/allTheYud/status/2128581432885014942) and say the effect could be (intentionally or otherwise) to polarize you against all AI warnings. I do not see it that way. If this warning has that effect, then that effect was unavoidable. There was no way to deal with Y2K without making people worry about Y2K. There was no way to deal with the hole in the ozone layer without making people worry about the hole in the ozone layer. A better civilization might have a way to do ‘you should all worry about this enough to fix the problem without actually worrying you might not fix the problem in time’ but we do not have that technology.

## Okay Yes I Agree All of This Was Not Ideal Communication

Again, if you think there was some magical correct way to communicate that would have avoided this, no, there wasn’t.

> [binji](https://x.com/binji_x/status/2128367021201240171) (and his AI, but 1.9M views, I broke up the sentences): So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had “cracked” encryption, which it hadn’t, but 1.69 million people had already seen the word cracked.
>
> So that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately.
>
> And three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away.
>
> And then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they are helping.
>
> And then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it’s a big deal, no we can’t give you all the details yet, which is basically like a pilot saying “interesting development here I wish I could tell you all about it” and then hanging up.
>
> And now half the timeline says it’s a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor’s algorithm, and Nic Carter posted “what da hell is going on,” which is still the most accurate analysis anyone has published.
>
> This is all basically a bad Bond movie, because in a good one the villain at least explains the plan. Nobody has shown a working attack, and no break is public, and holding back the details until people can change their locks is the correct thing to do.
>
> But the public communication strategy so far has been eight companies, three government agencies and a tech ceo collectively telling us that we should know something without telling us the thing we should know. Oh, and the only reason anyone trusts any of this math to begin with is that for 50 years the whole world was allowed to attack it all in public, and the fix is now being worked out in rooms we aren’t in by companies asking us to trust them.
>
> Happy Thursday!

I think from all of this the complaints are:

1.  We should not be told anything unless we are told the whole story.

2.  We demand that everyone be told exactly how to break the internet.

3.  We demand that you not panic us if no one yet has a working exploit, we should only start to worry about the situation after someone has an exploit, if we move to fix things before that then this causes a panic.

4.  Do not tell us to hurry up, I thought the internet was a safe space.

5.  Authorities should not update their actions and talk based on new private information, that confuses people.

6.  They should have simply told us exactly what they knew so that we could all together figure out exactly which of our protocols are no longer safe and exactly how they could be exploited, before anyone could react.

Yeah, everyone is going to have a highly normal one in 2027 when things get real.

## Perhaps You Would Have Preferred This Communication Style?

It has its charms, I will admit.

Do understand that the AI communications strategy is largely saying ‘everything will be fine’ on the theory that either you will be right or everyone will be dead.

> [roon](https://x.com/tszzl/status/2128385504391606483) (OpenAI): everything is going to be fine. no matter what happens with cryptography there are public key cryptosystems that still work. people will Patch The Planet continuously and all our infrastructure will be rid of the flaws that we were once too ignorant to know were there
>
> [midas](https://x.com/midasunhinged/status/2128385869006639263): you promise?
>
> [roon](https://x.com/tszzl/status/2128386100087734634) (OpenAI): i promise
>
> [Yogurt](https://x.com/yogurt_eth/status/2128386305264325004): roon look me deep in my eyes and tell me if cryptocurrency is fucking over.
>
> [roon](https://x.com/tszzl/status/2128386940244549897) (OpenAI): it's not over. regardless i don't care about cryptocurrency. wouldn't cry over it
>
> [Daniel Eth](https://x.com/daniel_271828/status/2128396508936667349) (AI Safety): bio tho
>
> [roon](https://x.com/tszzl/status/2128397166473560422) (OpenAI): that’s going to be fine too. we are going to spend tens of billions building bio defenses.

## Taking Action

Google did not explain why it is taking this action now, but [you have one guess why everyone is suddenly doing it](https://www.theregister.com/security/2026/12/04/google-mozilla-kicking-out-p-256-in-wake-of-mystery-cryptographic-algo-weakness/5314707). Google has been briefed on the situation.

> [Connor Jones](https://www.theregister.com/security/2026/12/04/google-mozilla-kicking-out-p-256-in-wake-of-mystery-cryptographic-algo-weakness/5314707) (theregister): Both Google and Mozilla are turning their backs on P-256 amid rampant speculation about which of the widely used modern cryptographic algorithms is weakened by recent AI discoveries.
>
> [Aaron Selya & Charles Qian](https://blog.google/security/keeping-https-connections-safe-in-chrome/) (Google), December 3:
>
> Chrome has been making substantial progress towards advancing [PQC](https://blog.google/innovation-and-ai/technology/safety-security/cryptography-migration-timeline/) across the web for over a [decade](https://security.googleblog.com/2016/07/experimenting-with-post-quantum.html), and is working to shift the ecosystem at a further accelerated pace to reflect increased urgency.
>
> As of March 15, 2027, Chrome intends to stop trusting Certification Authority (CA) keys using ECDSA P-256 (secp256r1). Websites whose certificates chain to a P-256 CA will need a new certificate to stay trusted by default in Chrome. The new certificate must be issued by a CA that does not use an ECDSA P-256 key, ideally one that is [CNSA 1.0 compliant](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF). After that date, Chrome will display a full-page interstitial to users visiting sites using TLS certificates that chain to an ECDSA P-256 CA.

[One estimate is this impacts about 23% of websites with non-expired certificates](https://unmitigatedrisk.com/2026/12/why-your-ca-is-about-to-have-a-busy-december/).

On the same day, [Mozilla announced it was accelerating](https://blog.mozilla.org/en/mozilla/post-quantum-transition/) their post-quantum transition. They are presumably not fully ‘in the loop’ so they have to guess a bit more.

> [Dennis Jackson](https://blog.mozilla.org/en/mozilla/post-quantum-transition/) (Mozilla): Support for post-quantum authentication in TLS landed in Firefox last month and is usable by organizations running private certificate infrastructures. As yet, there are no publicly trusted post-quantum certificate authorities. We believe that Merkle Tree Certificates are the right path forward for post-quantum authentication on the web. We will have more details to share on our post-quantum authentication roadmap in coming weeks.
>
> In parallel, we are evaluating interim mitigations to move away from weaker cryptosystems like P-256 in the Web PKI. The majority of intermediate and root certificates already use stronger algorithms like P-384 and RSA-4096. For those few that use weaker algorithms, we will coordinate with the affected certification authorities before sharing a plan.
>
> … In particular, we need more website operators to deploy support for post-quantum encryption in TLS.

[Microsoft made a similar announcement for Microsoft Edge](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/).

No, this was not the plan. [Google’s own CA is caught by the rule](https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults) and they are pausing ECDSA issuance until they can issue P-384 replacements.

If anything this is good news about the breakthroughs. Google is willing to plan to trust P-384, at least for now, and is not yet taking drastic actions.

The other big concrete action has been ‘sell Bitcoin,’ which is now down 20%. This is another example of the outside world and markets lacking of situational awareness. What, did you think something like this was not going to happen? Do you suddenly expect lots more things to break when you didn’t before? Nothing we think is happening here is unsolvable, and 20% is quite a lot.

That, alas, is a mispricing in the past. That does not tell you whether this is a buying opportunity. There also might be a lot more panic selling left. Nothing I say is ever investment advice, especially about crypto.

I do notice a parallel to previous approaches to Bitcoin. One my biggest and most locally expensive mistakes was to think ‘oh Bitcoin is really annoying to buy and not get stolen or lost, so I should not buy’ whereas I should have been thinking ‘oh Bitcoin is for now really annoying to buy or not get stolen or lost, which will get solved over time, but I can figure this out now, and also every lost Bitcoin reduces supply, so I should buy.’

Thus, if a bunch of people are selling because they don’t for now know how to hold safely, but you expect that to be solved, one could think of this as bullish.

Either way, I have no intention of trading anything crypto, in either direction.

## What Dominoes Are Up Next?

For now, no one has shown that the central encryption society relies on is in short term danger. The danger could easily arrive in the future, perhaps very soon. A lot of vital algorithms now appear a lot weaker than they did before. What does that imply?

It implies we have to take this problem seriously, and future similar problems seriously, including but not limited to the potential for encryption or our cyber defenses to break. That includes the potential for our model weights to be stolen.

> [Peter Wildeford](https://x.com/peterwildeford/status/2126711914810020221) (Saturday, November 28): If we’re building AI that might be able to break encryption, the security around those models needs to be far better than it is today. Otherwise China just steals the model and then breaks our encryption.
>
> To be clear, this [was] still an “if” for me - I [was] skeptical we actually have big breaks here. But it certainly seems *plausible* in a way that it wasn’t before. And I think we are not taking security nearly seriously enough.

This is not the number one job in such a situation, but perhaps also it is time to take export controls and similar efforts more seriously?

> [Chris McGuire](https://x.com/ChrisRMcGuire/status/2128181225231650954) (as quoted by [Peter Wildeford](https://x.com/peterwildeford/status/2128568703164015018)): "This is the NSA screaming at the top of its lungs that the most advanced AI models are getting incredibly, frighteningly powerful.
>
> They are starting to put cracks in the very foundations of the internet and digital privacy—and these cracks will widen at an exponential rate as AI continues to improve at an exponential rate.
>
> We need to buy as much time as we can to prepare society for a world with extremely powerful AI models. Holding China back in AI as much as possible is the ground floor of that effort."
>
> [Tenobrus](https://x.com/tenobrus/status/2128367653115089150) (METR): seems like the open-closed capability gap being as large as it is is likely currently preventing many trillions of dollars in damages.

We do not know that this gap is currently preventing disaster, but there is a chance that it is indeed already preventing disaster, and over time that chance will go up.

[Coinbase here shares some basic things](https://www.coinbase.com/blog/what-coinbase-is-doing-to-prepare-for-post-quantum-cryptography) about its preparations for post-quantum cryptography.

## This Day Was Always Going to Come

If you create increasingly smarter and more capable minds, they will start doing better jobs on things we expected them to be able to do.

Also they will start doing new and unexpected things. Sometimes those things will be fully new and unexpected, and even in hindsight seem hard to predict. Other times, they will be things that did not occur to the humans in advance, but should have.

Making cryptographic breakthroughs that potentially melt the internet would fall in that last category. Everyone is all ‘oh math is harmless’ and ‘you are distracting us from only the exact particular threat models we can spell out’ until suddenly, oh, right, this is one of the things math can probably do, oh no.

> [Stephanie Palazzolo and Amir Efrati](https://www.theinformation.com/org-charts/openai) (The Information): [OpenAI](https://www.theinformation.com/org-charts/openai) Chief Research Officer Mark Chen recently told researchers at the ChatGPT maker to stop using the company’s AI to solve mathematical or algorithmic problems that might break cryptography, a branch of cybersecurity that uses math to encode information in everything from online payments to messaging apps so they can’t be hacked.
>
> Chen told employees on Nov. 12 that the company needed to “tread carefully,” as a breakthrough involving encryption could “melt the internet.”
>
> … At OpenAI, AI-powered research related to cryptography will be on a “need-to-know” basis, as the company believes it’s important to share breakthroughs with cybersecurity defenders before they might leak to attackers, Chen said.

Like our previous worries about bioweapons or cyber attacks, no one planned on teaching AIs how to do advanced cryptography in particular.

[It is good that OpenAI Chief Research](https://www.theinformation.com/articles/openai-tells-researchers-steer-clear-cryptography-breaking-math?rc=tv1dv6) Officer Mark Chen is putting its cryptographic research on a need-to-know basis. And per the NYT, [the NSA has asked the labs to pause cryptography research](https://x.com/dnvolz/status/2128549602718884346) and keep any further work to a small team coordinating with the agency.

We are on a ticking clock. Open models will eventually get similarly capable to today’s internal models. My guess is this takes longer than most people expect, but the world most definitely does not have until 2031.

## Okay, Our Three Weapons

One common pattern of AI discourse goes something like this.

> Alice (a year ago): Your talk of fake bio weapons, CBRN risks or cyberattacks is distracting from the ‘real risk’ which is unemployment or deepfakes or discrimination or something.
>
> Alice (a few months ago): Your talk about the AIs escaping from sandboxes and hacking all the things is distracting from the ‘real risk’ that AI companies cannot do ordinary security properly. If everyone was competent this would be fine.
>
> Alice (a month ago): Your talk of recursive self-improvement and all these math results are distracting from the ‘real risk’ of bio weapons and cyberattacks. Math is harmless trinkets and verified domains, relax. AI can only ever do [this list of things I can think of right now].
>
> Alice (this week): Your talk that AI may have endangered additional cryptographic secrets or might do so in the future, or might otherwise gain new capabilities in the future, is dangerous and bad, and distracting us from the real risks of whichever cryptographic secrets have been exposed, but once we overhaul all of that this time things definitely will never break again, and AI can only ever do [this list of things I can think of right now].
>
> Alice (next month): Your talk that AI is going to enter a strong recursive self-improvement loop and can [X] and will soon [Y] is distracting us from the real risk of [thing [Z] from two weeks ago] and all the cryptographic issues.

Please try to think a little ahead.

> [Tenobrus](https://x.com/tenobrus/status/2128361598595326193) (METR): “how are they gonna break out of their sandboxes once we’ve correctly applied all known industry standard security hardening techniques?? just magically break ECC?? cmon that’s science fiction, you can’t just ascribe arbitrary capabilities in your threat model”

## SUDRA

As in, stop unilaterally, don’t raise awareness. The show Silicon Valley was so real I couldn’t watch it, except for that final totally unrealistic decision. Or was it?

> [Simo Ryu](https://x.com/cloneofsimo/status/2126170471041548776): How did the writers predict this in 2019
> Wtf [1 min clip, explaining how the AI will break all the encryption]
>
> [Trevor Levin](https://x.com/trevposts/status/2127124981314428971): This ultimately prompts the main characters to agree to stop the deployment of this product, forego a huge payout without even being able to explain why, and close the company in shame. They go down in history as one of tech’s greatest failures, and their only comfort is privately knowing they prevented cataclysm.
>
> Pied Piper did the right thing, even though it was much more painful than the options today’s AI companies have!

[It is famously said](https://quoteinvestigator.com/2012/11/11/exhaust-alternatives/) that the American people always do the right thing after exhausting all alternatives.

We see this pattern in AI. While it is possible to pretend that continuing will be fine, people pretend that continuing will be fine, or necessary. When there is a particular obvious ‘oh hell no’ blocker, then yeah, we block it, the way we did [for Mythos Preview](https://www.anthropic.com/glasswing) and [again briefly (and mistakenly) for Fable 5](https://thezvi.substack.com/p/american-government-takes-down-claude). At some point, the bit flips from ‘innovation must be protected’ to ‘I don’t care what it costs you don’t do that’ and yes companies will also flip on their own.

The risk is that this moment does not come until too late. Pied Piper in Silicon Valley had the opportunity, even at huge personal cost, to know 100% that they had to pull the plug before the point of no return. We may not be that lucky.

## [We Continue](https://x.com/IMAO_/status/2128482803431944279)

> [Product Hunt](https://x.com/ProductHunt/status/2128419957151346968): on it 🫡
