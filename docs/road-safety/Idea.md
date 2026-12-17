# Thakaan: keeping heat-tired delivery riders off the road, and the people around them safe

**Road Safety Innovation Challenge and Hackathon 2027 · Theme 2: Protecting Two-Wheeler Riders and Pedestrians · Team Bhole Chature**

## 1. Theme

Theme 2, Protecting Two-Wheeler Riders and Pedestrians. Thakaan protects **two-wheeler riders**, specifically app-based delivery riders, and the **pedestrians** those riders could hit: it warns a rider going the wrong way down a one-way street, slows them to 30 km/h where people walk, and turns a passing rider into a first responder when someone is hurt.

## 2. Problem definition

Two-wheeler occupants were 46.2% of India's road deaths in 2024, and people aged 18 to 45 were 66.1% (figures from the challenge brief). App-based delivery riders sit at the centre of both groups: young, on two-wheelers, and on the road 8 to 12 hours a day under delivery-time pressure.

Their crash risk rises with two things nobody measures during their shift:

- **Heat.** Riding at noon in an Indian summer, with a stop at every red light over hot tarmac, slowly raises body strain. Heat slows reactions and judgement before the rider feels ill.
- **Tiredness.** Long hours and short sleep make riders drowsy, and a drowsy rider is the last to notice.

The same riders are a danger to people on foot. In 2023 two-wheelers were the vehicle that hit 28.2% of the pedestrians killed in India, more than cars (24.7%), and pedestrians were 20.4% of all road deaths (MoRTH, Road Accidents in India 2023). Wrong-side driving caused 5.4% of road deaths in 2022, second only to speeding (MoRTH, 2022), and a delivery rider saving a U-turn is a familiar sight.

The specific problem we address: **a rider who is too hot or too tired to ride safely gets no warning, keeps riding, and if they crash, help is slow to reach them; and nothing tells a rider in a hurry when they are putting the people around them at risk.**

## 3. Road users and place

- **Users:** app-based food, grocery and parcel delivery riders on two-wheelers in Indian cities, and the pedestrians around them: people at crossings and bus stops, children near schools, shoppers in market streets.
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

**Wrong way down a one-way street.** The offline map knows which streets are one-way. Every road within 15 m of the GPS fix is checked against the rider's heading; only when no road there allows that direction and a one-way street forbids it, and after 40 m of riding that way, the phone says: "Wrong way on a one-way street. People crossing are looking the other way. The legal way is about 62 seconds longer." The seconds come from routing the legal way and the free way to the drop point and subtracting. People crossing look toward the traffic they expect: in a study of junction crashes, drivers turning scanned the usual direction and missed cyclists coming from the other side (Summala et al., 1996). Divided roads, where two one-way carriageways run side by side, never warn.

**30 km/h where people walk.** 1,978 zones from OpenStreetMap cover the demo area: 446 marked crossings, 107 bus stops, the grounds of 75 schools (on school days, 07:00 to 09:30 and 12:00 to 16:30 only) and the market streets. Inside a zone the speed reference drops from 50 to 30, the speed WHO asks for wherever people walk among traffic. Above 35 km/h for 3 seconds, the phone names the place and prices the risk: "Bus stop, people step out from behind the bus. Slow to 30. It costs only 2 seconds. A crash at 45 is 5 times as likely to kill as at 30." The cost is the seconds that 30 takes over the rest of the zone. London's 20 mph zones cut road casualties by 41.9%, most for young children (Grundy et al., BMJ 2009).

**"Someone is hurt": a first-responder button.** On the Ride tab, the Today screen and the riding screen. It opens the dialler with 112 or 108 filled in, shows the GPS position to read to the operator, and sends an anonymous "someone is hurt here" over the crew mesh: every Thakaan phone in Bluetooth range hears it and passes it on, up to 3 hops, for 30 minutes, with no internet. A rider who hears it sees "Someone is hurt about 600 m away" and a **Ride there** button that routes them to it. The model is Stockholm's lay-responder dispatch, where texting volunteers within 500 m of a cardiac arrest raised bystander CPR from 48% to 62% (Ringh et al., NEJM 2015). Because three in four Indians said they would not help a crash victim, most for fear of the police and courts (SaveLIFE Foundation survey), the screen also shows the helper's rights, in the rider's language and in English: no civil or criminal liability (Section 134A, Motor Vehicles Act), no one can force them to give their name or address, and they are a witness only if they agree (Good Samaritan Rules, 2020). Six first steps follow: shield them with the bike, call 112, leave the helmet on, press on bleeding, move them only from fire or traffic, nothing to eat or drink.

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
8. **It protects the people a rider could hit, from the rider's own phone.** Wrong-way and pedestrian-zone warnings need no roadside hardware: the one-way rules and the zones are in the offline map, and the voice reaches the one person who can slow down.
9. **A crash victim's nearest help is often another rider.** The "Someone is hurt" alert travels phone to phone over Bluetooth with no internet, and comes with the legal protection that removes the main reason people do not stop.
10. **Offline and private.** No internet permission. Pulse, face and voice never leave the phone; a supervisor sees only the level.

## 6. Road safety impact

The mechanism is simple: fewer heat-tired and drowsy riders on the road at the worst moments, and faster help after a crash.

- **Fewer impaired-riding minutes.** Riders at Danger are stopped before they start; riders who become drowsy or strained mid-ride are told to stop.
- **Slower riders where people walk.** Every pass above 35 km/h through a crossing, bus stop, school or market zone is spoken to once and counted, and the ride summary counts wrong-way stretches, so a platform can see both fall.
- **More bystanders who stop.** Anyone hurt on the road, rider or pedestrian, can get a nearby rider and a 112 call within a minute, and the helper carries their rights on screen.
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
- Two-wheelers were the impacting vehicle for 28.2% of pedestrian deaths in India in 2023; pedestrians were 20.4% of road deaths. MoRTH, Road Accidents in India 2023. https://morth.nic.in/sites/default/files/Road-Accident-in-India-2023-Publications.pdf
- At junctions, drivers turning scanned the usual direction of traffic and missed cyclists coming from the other side. Summala et al., *Accident Analysis and Prevention*, 1996. https://pubmed.ncbi.nlm.nih.gov/8703272/
- London's 20 mph zones reduced road casualties by 41.9%, with the largest effect for young children and for killed or seriously injured. Grundy et al., *BMJ*, 2009. https://pubmed.ncbi.nlm.nih.gov/20007666/
- Dispatching lay volunteers by phone to cardiac arrests within 500 m raised bystander CPR from 48% to 62%. Ringh et al., *NEJM*, 2015. https://pubmed.ncbi.nlm.nih.gov/26061836/
- 74% of people surveyed in seven Indian cities were unwilling to help a road crash victim, most for fear of police and court procedures. SaveLIFE Foundation, 2013. https://www.grsproadsafety.org/survey-in-india-reveals-that-3-out-of-4-bystanders-would-not-help-an-injured-road-crash-victim/
- A Good Samaritan is not liable for civil or criminal action for injury or death of the victim (Section 134A, Motor Vehicles Act 1988, inserted 2019); no one can compel them to disclose their name or address (Good Samaritan Rules, G.S.R. 594(E), 29 September 2020). https://pib.gov.in/PressReleasePage.aspx?PRID=1660551
- In a 2025 survey of 1,000 Indian platform workers in 10 cities, 27% reported a traffic accident and 62% a near miss (self-reported, not peer-reviewed). https://trak.in/stories/27-gig-workers-encounter-accidents-25-work-more-than-70-hrs-week/

**That the solution works as built:**
- 620 automated tests pass, including the fail-safe property test, 10 tests for the pull-over guard, 8 for the sleep clock (checked against the paper's worked values), 7 for the glare warning, 6 for the speed coach (checked against WHO's 1% to 4% figure), 5 for the dusk reminder, 10 for crash detection (crash, pothole, hard braking, short stop, lost GPS, a phone dropped while parked, and a full crash through the shift engine), 12 for the wrong-way warning (including legal routes across the real map that never warn and a real one-way street ridden backwards that does), 8 for the pedestrian zones and 6 for the hurt alert and rights card.
- On two Android 14 emulators, with GPS fed point by point: a ride the wrong way down a real one-way street (spoken warning with the 62-second legal cost), a pass through a bus-stop zone at 45 km/h (banner and spoken warning), the ride summary counting both, Call 112 opening the dialler, and a hurt alert sent from one emulator and received by the other over emulated Bluetooth, whose **Ride there** set the route.
- On an Android emulator: setup, sensing, a simulated fall with no answer (crew, supervisor, then SMS and 112 offered at about one minute), "I'm OK" without getting up (crew asked), and offline routing.
- On an Android 8.0 emulator with 2 GB of memory and 2 cores: setup, sensing, the fall check through to the alarm, the pickup check and a ride, with no crash.
- On a real phone, earlier: the strain level, the core-temperature filter against its 7 published reference vectors, offline routing, the collapse countdown, and the safety checks.

**Where it fails or is unproven (stated plainly):**
- **No accuracy figure exists** for crash detection or drowsiness. The thresholds are design values, not tuned on real riders or real crashes.
- **Night, rain and helmets:** the eye reading needs a visible face in usable light. At night, behind a tinted or fogged visor, or in rain, it often cannot read the eyes, which gives no eye-based drowsiness warning (it never wrongly says "fit"). The sleep clock still warns, but only if the rider answered the sleep questions, and its parameters are group averages, not fitted to the rider.
- **Phone placement:** a phone falling off its mount at speed looks like a crash (one false prompt, cancelled with a tap). A crash under 15 km/h, or with no GPS fix just before it, is missed by the crash rule.
- **Speed numbers:** the Power Model was fitted to mean speeds on whole roads and fits highways better than city streets, and the app knows no posted limits, only WHO's 50 km/h. The Auckland figures are associations, not a measured effect of a vest.
- **Wrong way:** about half of the one-way length on the demo map (51.5 of 104.4 km) can warn; next to a parallel road or the other carriageway the phone cannot tell which road the rider is on, so it stays silent.
- **Pedestrian zones:** only as complete as OpenStreetMap; many crossings and bus stops are not mapped, school hours are a fixed guess, and the radii are design values.
- **Hurt alert:** reaches only Thakaan phones with the crew mesh on, within Bluetooth range plus 3 relays. Tested between two emulators, not two phones on a street. The first steps are general first aid, not medical advice.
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
