# Thakaan: keeping heat-tired delivery riders off the road

**Road Safety Innovation Challenge and Hackathon 2027 · Theme 2: Protecting Two-Wheeler Riders and Pedestrians · Team Bhole Chature**

## 1. Theme

Theme 2, Protecting Two-Wheeler Riders and Pedestrians. Thakaan protects **two-wheeler riders**, specifically app-based delivery riders. It does not protect pedestrians, and we do not claim it does.

## 2. Problem definition

Two-wheeler occupants were 46.2% of India's road deaths in 2024, and people aged 18 to 45 were 66.1% (figures from the challenge brief). App-based delivery riders sit at the centre of both groups: young, on two-wheelers, and on the road 8 to 12 hours a day under delivery-time pressure.

Their crash risk rises with two things nobody measures during their shift:

- **Heat.** Riding at noon in an Indian summer, with a stop at every red light over hot tarmac, slowly raises body strain. Heat slows reactions and judgement before the rider feels ill.
- **Tiredness.** Long hours and short sleep make riders drowsy, and a drowsy rider is the last to notice.

The specific problem we address: **a rider who is too hot or too tired to ride safely gets no warning, keeps riding, and if they crash, help is slow to reach them.**

## 3. Road users and place

- **Users:** app-based food, grocery and parcel delivery riders on two-wheelers in Indian cities.
- **Place:** hot Indian cities. The working build carries an offline map of central Bengaluru; any city's OpenStreetMap extract can be added.
- **Deployer:** a delivery platform or a rider union, offering the app to its riders. It runs on the rider's own Android phone.

## 4. Proposed solution

Thakaan is an Android app that runs entirely on the rider's phone, offline, with no internet permission. It acts at three moments.

**Before a ride: a 2-minute pickup check.** The front camera reads the rider's eyes for drowsiness, the rear camera and torch read the fingertip pulse, a short tapping game checks coordination, and the rider says how they feel. These combine with the day's heat exposure into one strain level: Cool, Warming, Strained or Danger.
- Danger: **do not ride**. No "ride anyway" button.
- Strained, drowsy eyes, or a reported symptom: rest first, with a timer.
- Fit needs positive evidence. If the camera cannot see the eyes, the answer is "look again", never "fit".

**While riding: a spoken pull-over guard.** The front camera reads the eyes in short windows (not at stops, not near the drop point, not when the phone is hot). If it sees drowsy signs, or the strain level reaches Strained or Danger, the phone **says** "pull over in shade and drink water, it takes 5 minutes" in the rider's language (Hindi, Kannada, Tamil, Telugu or English). It never asks for a tap while the bike is moving. It repeats every minute until the rider stops, then thanks them. The ride summary counts prompts that were not followed.

**The sleep clock: a warning that needs no camera.** The daily check-in asks two one-tap questions: hours slept and wake time. From these the app runs the Three-Process Model of Alertness (Åkerstedt, Folkard and Portin, 2004), a published model used to check the shift plans of train drivers and airline crews. It predicts alertness through the day and shows "alert until about 01:15". Once the prediction falls below the model's sleepiness line, where the paper reports brain-wave signs of sleepiness sharply increasing and sometimes doubling, the pickup check asks for a 20-minute nap and the ride guard says so aloud, at most every 15 minutes. This covers night riding and visors, where the camera cannot see the eyes.

**Low-sun glare.** From the sun's position and the GPS heading, the phone says "Sun in your eyes. Slow down and keep a bigger gap" when the rider heads into a low sun, and warns that oncoming drivers may not see them when the sun is behind. The 25° limit is the angle at which older drivers are dazzled, as cited by a Taiwan study of 100,411 pedestrian crashes (BMJ Open, 2019), which found glare-related crashes more likely to kill.

**Speeding, priced in seconds.** Riders speed to save time. Above 55 km/h the phone says what that buys and what it costs: "You are at 62. Slowing to 50 for the 4 km left costs only 56 seconds. A crash at 62 is 2.4 times as likely to kill." The risk is the Power Model as WHO states it: every 1% more speed means 4% more risk of a fatal crash; 50 km/h is WHO's urban limit. The ride summary adds up the seconds that riding above 50 actually saved.

**Be seen at dusk.** When the sun drops low, and again when it is dark, the phone says once: headlight on, wear something reflective. In the BMJ's Auckland study, riders in reflective or fluorescent clothing had 37% fewer crash injuries, and riders in a white helmet 24% fewer.

**After a crash: detection and a help ladder.** If the rider was moving at 15 km/h or more, the phone feels a hard impact (3 g), and the rider is still stopped 8 seconds later, the phone asks aloud "are you OK?".
- "I'm OK", followed by standing up and walking: nothing more happens.
- No answer: it asks the rider's crew nearby over Bluetooth (no internet needed) and the supervisor at once, then, about a minute later, offers an SMS to the emergency contact with the location, and shows 112.
- "I'm OK" but not getting up: it asks the crew first, then the supervisor and the SMS if nobody comes.

**Between rides:** routes at Strained or Danger favour shaded roads and add a water stop, with the extra minutes shown. Drink and rest reminders are spoken.

## 5. Novelty

1. **Crash risk is judged from the rider's body, not from the road.** Existing rider safety tools (helmets, ABS, speed alerts) protect against the road. Thakaan watches whether the rider is fit to be on it, using only the phone they already carry.
2. **A fit-to-ride gate with positive evidence.** The app has to see the rider's eyes and a non-strained level before it says "fit".
3. **Voice-only while moving.** Every in-ride prompt is spoken, with its time cost, in the rider's language. The screen is never the channel at speed.
4. **Crash detection that does not need the rider to lie still.** Fall detectors on phones and watches usually wait for stillness. A hurt rider who is conscious moves, and needs the question most; Thakaan uses the bike's speed instead.
5. **Fail-safe by design.** Losing information (no GPS, no face, no pulse) can never lower a warning. This rule is checked by a property test that runs 1,500 randomly generated shifts with information removed or corrupted.
6. **Two warnings that work when the camera cannot.** The sleep clock predicts sleepiness from sleep and the time of day with a published fatigue model, and the glare warning works from the sun's position. Neither needs to see the rider's face.
7. **It argues with the rider's real reason for risk.** A rider speeds to save time, so the speed coach answers in time: the seconds saved against how much likelier a crash is to kill.
8. **Offline and private.** No internet permission. Pulse, face and voice never leave the phone; a supervisor sees only the level.

## 6. Road safety impact

The mechanism is simple: fewer heat-tired and drowsy riders on the road at the worst moments, and faster help after a crash.

- **Fewer impaired-riding minutes.** Riders at Danger are stopped before they start; riders who become drowsy or strained mid-ride are told to stop.
- **Faster help after a crash.** A crash that leaves the rider unable to call is turned into a crew, supervisor and SMS alert within about a minute.
- **A measurable behaviour change.** The app records how often riders pulled over when told to, which a platform can act on (for example, not penalising a rider for a rest the app asked for).

We have not shown that Thakaan reduces crashes. That needs the pilot in section 8.

## 7. Evidence

**That heat and drowsiness cause crashes:**
- Motorcycle crash attendances in Sabzevar, Iran (2011 to 2017) rose on hot and extremely hot days, with heat giving the largest risk estimates; about 11% of attendances were attributed to non-optimal temperatures. *Environmental Science and Pollution Research*, 2022. https://link.springer.com/10.1007/s11356-022-21151-8
- Across 272 Latin American cities (2000 to 2019), road deaths were 1.16 times as likely on very hot days and 1.18 times on extremely hot days. SALURBAL, Drexel University, 2025. https://drexel.edu/lac/media/news/2025/October/heat-road-mortality/
- In Jinan, China, high temperatures were associated with road deaths over the following days, most strongly for motorcycle occupants. https://pmc.ncbi.nlm.nih.gov/articles/PMC11074458
- The driver was drowsy, measured by eye closure, in 9.5% of crashes in a large US naturalistic driving study (car drivers; no rider-specific figure found). AAA Foundation for Traffic Safety. https://aaafoundation.org/prevalence-drowsy-driving-crashes-estimates-large-scale-naturalistic-driving-study/
- In a study of 100,411 pedestrian crashes in Taiwan (2003 to 2016), 13,355 involved sun glare, and those were more likely to be fatal. *BMJ Open*, 2019. https://pmc.ncbi.nlm.nih.gov/articles/PMC6720250/
- The Three-Process Model of Alertness predicts sleepiness from sleep and the body clock, and was validated on truck drivers, train drivers and lab subjects. Åkerstedt, Folkard and Portin, *Aviation, Space, and Environmental Medicine*, 2004. https://pubmed.ncbi.nlm.nih.gov/15018267/
- Every 1% increase in mean speed produces a 4% increase in fatal crash risk (the Power Model). WHO road traffic injuries fact sheet. https://www.who.int/news-room/fact-sheets/detail/road-traffic-injuries
- Motorcycle riders wearing reflective or fluorescent clothing had a 37% lower risk of crash injury, and those with a white helmet a 24% lower risk, in a case-control study of 463 crashed and 1,233 control riders in Auckland. Wells et al., *BMJ*, 2004. https://pubmed.ncbi.nlm.nih.gov/14742349/
- In a 2025 survey of 1,000 Indian platform workers in 10 cities, 27% reported a traffic accident and 62% a near miss (self-reported, not peer-reviewed). https://trak.in/stories/27-gig-workers-encounter-accidents-25-work-more-than-70-hrs-week/

**That the solution works as built:**
- 594 automated tests pass, including the fail-safe property test, 10 tests for the pull-over guard, 8 for the sleep clock (checked against the paper's worked values), 7 for the glare warning, 6 for the speed coach (checked against WHO's 1% to 4% figure), 5 for the dusk reminder, and 10 for crash detection (crash, pothole, hard braking, short stop, lost GPS, a phone dropped while parked, and a full crash through the shift engine).
- On an Android emulator: setup, sensing, a simulated fall with no answer (crew, supervisor, then SMS and 112 offered at about one minute), "I'm OK" without getting up (crew asked), and offline routing.
- On an Android 8.0 emulator with 2 GB of memory and 2 cores: setup, sensing, the fall check through to the alarm, the pickup check and a ride, with no crash.
- On a real phone, earlier: the strain level, the core-temperature filter against its 7 published reference vectors, offline routing, the collapse countdown, and the safety checks.

**Where it fails or is unproven (stated plainly):**
- **No accuracy figure exists** for crash detection or drowsiness. The thresholds are design values, not tuned on real riders or real crashes.
- **Night, rain and helmets:** the eye reading needs a visible face in usable light. At night, behind a tinted or fogged visor, or in rain, it often cannot read the eyes, which gives no eye-based drowsiness warning (it never wrongly says "fit"). The sleep clock still warns, but only if the rider answered the sleep questions, and its parameters are group averages, not fitted to the rider.
- **Phone placement:** a phone falling off its mount at speed looks like a crash (one false prompt, cancelled with a tap). A crash under 15 km/h, or with no GPS fix just before it, is missed by the crash rule.
- **Speed numbers:** the Power Model was fitted to mean speeds on whole roads and fits highways better than city streets, and the app knows no posted limits, only WHO's 50 km/h. The Auckland figures are associations, not a measured effect of a vest.
- **Rural roads:** the offline map is city-only, and GPS speed is less reliable with poor sky view.
- **Translations:** the Hindi, Kannada, Tamil and Telugu lines need review by native speakers.

## 8. Feasibility

- **Built and running:** the code is in the repository, with a README to build and run it. Everything shown in the demo video runs from the repository.
- **Hardware:** any Android 8.0+ phone, including budget 32-bit phones, with front and rear cameras, an accelerometer and GPS. Every model runs on the CPU; no special chip is needed. No wearable is needed; a Wear OS watch is optional.
- **Cost to run:** no server and no data plan. Upkeep is the app itself and yearly map updates.
- **Who deploys it:** a delivery platform or rider union, as an opt-in safety feature. Riders keep their data; the platform sees only levels.
- **Pilot:** about 50 riders for 4 weeks in one city, comparing near misses and crashes with a matched group, and logging how often riders pulled over when told to. Before the pilot: staged drops of a mounted phone and logged rides over potholes and speed breakers, to set the crash thresholds; and drowsiness readings from riders at the end of long shifts.

## 9. Team

Team Bhole Chature: Arush Kumar Jain (team leader), Naman Bhandari and Bhavya Garg. The heat-strain engine, sensing and routing were built first. The road-safety features listed in the README ("What is new for this challenge") were added for this challenge. Every dataset, model and library used is credited in the repository's README and `docs/`.
