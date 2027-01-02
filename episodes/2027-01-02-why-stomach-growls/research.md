# Why your stomach growls: the cleaning wave between meals, and where you are on its clock (Saturday Short, Jan 2, 2027)

Claude's pick. The topic queue (topics/bodyscope.md) was empty, so the run chose its own topic.

Title: "Why Does Your Stomach Growl? It's Running a Cleaning Cycle 🧹"

## Three candidates
1. **Why your stomach growls, and that the growl belongs to a cleaning wave.** Chosen.
   - Demand: vidIQ keyword tool, January 2, 2027 (5 credits): "stomach growling" 83,229 searches a month (up 81%, competition 52 of 100, 43% of it from the US), "growling stomach" 80,657 (44), "stomach noises" 13,686 (up 117%, 32).
   - Everybody has had it, often in a silent room, and nearly everybody thinks it only means "hungry".
   - It can be heard in the first second of the video.
   - The timing is measured, so every viewer can find their own place on the clock.
2. Why you get goosebumps. Universal and visual, but the answer (a leftover from fur) is widely known already.
3. Why yawning is contagious. Popular, but the causes are disputed and there is little to show inside the body.
   Not used before: posted topics are birth control, gum, knuckles, flu, clotting, bench press, muscle growth, alcohol, the cold plunge and hiccups.

## Angle
A clock of the hours since your last bite runs along the top of the video, from 0 to 8. The viewer is told in the first
nine seconds that they are on it, sees what happens at every stop, and is asked "under or over 4 hours?" at the end.

## Today's one test
- The channel's Shorts hold viewers 20 to 30 seconds and have 0 comments (Metricool, YouTube: swallow a pill 1,800 views / 26 s, flu 1,373 / 30 s, knuckles 1,366 / 24 s, bench press 1,284 / 20 s).
- **Test: put the viewer on the clock.** Success = an average view above 30 seconds or at least three comments with UNDER or OVER. Check on January 5, 2027. (Yesterday's test, counting hiccups, is judged on January 4.)

## What is shown and where it comes from
| On screen or spoken | Source |
|---|---|
| A housekeeping wave sweeps the stomach and small bowel during fasting; eating stops it | Du 2018, Deloose 2012, Deloose & Tack 2016 |
| First cleaning wave around hour 4 | Cassilly 2008 (239 minutes, standard error 23, 15 healthy people) |
| Food left after 1, 2 and 4 hours: 69%, 24%, 1% | Tougas 2000 (median 69, 24 and 1.2%, low fat meal, 123 volunteers) |
| Motilin from the small intestine calls the wave | Tack 2021 |
| Up to three hard squeezes a minute, for minutes | Tack 2021 |
| It comes back after about 2 hours | Tack 2021 (about 130 minutes), Du 2018 (80 to 150 minutes) |
| The sound is made by oscillating gas bubbles; small = high, big = low | Liu 2010 |
| About twice as much sound during the wave | Tomomasa 1999 (upper belly 59.0 to 132.8, lower belly 98.1 to 188.5; 2.25 and 1.92 times) |
| Hunger 27.4 in the quiet phase, 62.5 in the stomach's wave | Tack 2016 (hunger signal), Tack 2021 (peaks) |
| Growling after a meal is not the cleaners | Du 2018 |

## How sure is this?
- **The wave, its steps and that food stops it:** textbook physiology, several reviews agree.
- **The clock is an average.** The wave came at 239 minutes in 15 people after one test meal; a bigger meal takes longer (von Schönfeld 1997: 168 minutes after 220 kcal, 398 after 1,100, eight men). The cycle varies from 80 to 150 minutes, also within one person. The video says "around", "roughly", and "After a light meal. Big meals take longer".
- **That bubbles make the sound** was shown with 24 recorded sounds and a physical model. It is the best supported explanation, and it does not exclude others (moving liquid, the wall itself).
- **Twice as loud:** small study, fasting volunteers; an index of sound per minute, so "twice as much sound", not twice as loud to the ear.
- **Hunger:** the wave and hunger go together, and giving motilin brings both on. The study is small. The video says "can" make you hungry and "can" ease until the next wave.
- **Growls also happen outside the wave.** The video says so about the time after lunch.
- The question is "under or over 4 hours", not "how many hours", so that nobody is invited to post a long fast.
- No advice: nothing about when to eat, fasting or which sounds need a doctor.

## Pictures
- Body, stomach, duodenum, small and large intestine, liver, lungs, heart, vessels, diaphragm, gullet, ribs, spine, brain: BodyParts3D 3.0 (CC BY-SA 2.1 Japan).
- `make_models.py` gives every point of the stomach and the bowel its place along the way, so the squeeze can travel. In the loops of the small intestine the order is simplified (marked PATH SIMPLIFIED).
- Drawn: food, crumbs, hormone dots, the see-through bowel with gas, the microphones, the sound bars (their heights follow the measured average ratio). Speeds are sped up and marked.
- The growl is synthesised (`sfx.growl`) and was tuned until two sound-recognition models called it "Stomach rumble". The ringing bubbles use 1,000 and 260 Hz, inside the range measured by Liu 2010.

Exact quotes: research/quotes.md. Computed values: calc[] in spec.json.
