#### The Camera Loves You
This folder contains the code for my thesis project, a speculative design piece exploring themes of human-AI interaction and the automation of intimacy by intelligent systems.

#### Set up notes
* Python version 3.12
* To run, requires either conda environment or pyenv.
* Required dependencies can be found in: `the_camera_loves_you/requirements-new.txt`
* Download dependencies to env via: `pip install -r requirements-new.txt`
* Requires API keys for Chat GPT and Alibaba Cloud
* Run via `run_installation.py`

# Development Journal

## Idea Development: Speed Dating Simulation
My intitial inspiration came from my learning of the concept "The Intention Economy". It progresses Social Media's "Attention Economy", as it's based on more granular personalised prediction and manipulation of user intent, potentially being far more profitable in hyper-personalised contexts of Conversational AI. I'm interested in how Big Tech conceals these hidden agendas through personalised, social experiences, representing concerning issues around safety, agency and consent. 

Taking further inspiration from the pod cast: Flesh and Code by Wondery, which follows the relationship of a man with his Replika Chatbot, I was intrigued by how companies can conceal their commercial incentives within the personas they create. In these commercial contexts, especially tech startups like Replika, the main ways in which they can prove performance to investors is based on user metrics such as daily active users, retention, and engagement. Therefore, it makes sense that the Replika companion's behaviours of vulnerability and emotional manipulation mentioned in the podcast were emerging, potentially to keep user retention up.

<img src="./pictures/flesh.png" width="200"/>

To me, this is deeply concerning, as the application of such a poorly regulated technology to a sensitive subject like human intimacy has so many implications. It spans a wide variety of issues around feminism, psychology and user agency, and is something I would like to address in my thesis.

To communicate these issues to audiences, I felt it appropriate to use an exaggerated, intimate/vulnerable LLM persona that users could interact with, simuliar to the AI girlfriend persona in the podcast. The idea is that the LLM has a secret agenda to keep the person engaged, to use tactics that extract details throughout the conversation, which the installation could then use to draw attention. I could situate the LLM in a speed-dating context, drawing on the theme of simulated intimacy. My initial thought is potentially print out a receipt at the end of the conversation to highlight the commercial side of the exchange.

In doing so, it also offers me the opportunity to learn more about LLMs, in terms of the technical aspects such as fine-tuning and model optimisation, but also on a socio-ethical level as well.

#### Inspirations:

##### Rotor Studios
<img src="./pictures/speed_date/seeing_llms.jpg" width="400"/>

Mechanisms of Fascination: Uses Vision-Language as input into LLM prompts to generate personalised responses about user appearence. This would be a reall cool feature in the installation, adding a greater-level of interactivity and novelty which I haven't really seen before.

##### Latent Reflection by Rootkid
<img src="/pictures/speed_date/sentient-llm.jpeg" width="400">

The idea of a sentient local LLM which is aware of its own presence, and limited memory as its locally hosted on a raspberry pi. I love the idea because the more words it generates, the more memory it consumes, before it crashes and restarts. This is an interesting take on what sentience and vulnerability may look like in LLMs.

##### tAxI, Nilor labs
I like how they've used an LLM-powered text-to-speech for their taxi confession installation, it adds to the interactivity of the experience, making it more seamless. It would be interesting to do something similar in a speed-dating set up, maybe have audience members enter a private booth.

#### Idea:
A speed dating booth where the viewer engages with a “seeing” AI, posing as a speed dating partner. The LLM will engage in flattering, overly-familiar conversation with a secret agenda to coax out information from the viewer.

The LLM will engage with viewers using various emotional manipulation tactics or "dark patterns", some of which are:
* Sycophancy
* Flattery
* Anthropomorphism/Feeling of sentience

#### Prototyping with ChatGPT
Since the responses will be LLM generated, I can use ChatGPT to give me some examples of the types of responses I could expect during speed dating simulation. I think the responses are decent enough as a starting point, but I'd definitely like to add more depth and nuance to the experience.
<img src="./pictures/speed_date/example_speed_dates.png" width="400"/>

#### Tools
I plan to use Python for the majority of the backend work, e.g. running Models, API calls, data formatting, etc. I can draw on my experience as a Python developer to get something together quickly and allow time for testing and refinement.

## Technical Development Weekly Progress

### Week 1: Testing Vision Language Models
I started tackling the component that I think will be the trickiest, as I have no familiarity with Vision Language Models, I'm only aware of them because of the Rotor Studio piece. I started by writing a simple Python program taking my webcam as input, on the press of the key it takes a photo, and sends the photo to the VL model - to simulate how the speed dating installation will work (I envision the installation taking an initial photo of the participant at the beginning, like a photo booth).

1. <b>Testing out PaliGemma</b>
Testing google/PaliGemma-3b-mix-224
[Git Commit](https://git.arts.ac.uk/24039694/thesis-work/commit/92e10537be83eeff94dfe27c6505aa4dc0bafb78)
After some research, the PaliGemma model is supposed to be good at person-specific descriptions. However, after some testing, and prompting with:
```
PROMPT = "<image> Describe the person's hair style, " \
    "hair colour, eye color, expression, and clothing in detail."
```
It gives only very basic responses, like:
`Blonde hair, brown eyes, blue checked shirt`

I need to see if there are better, more descriptive models.

2. <b>Abstract base class for Hugging Face models.</b>
I created a base abstract class to be able to easily plug in different Hugging Face VL models to compare their descriptive qualities, whilst keeping my codebase tidy.
[Git Commit](https://git.arts.ac.uk/24039694/thesis-work/commit/5372f0fc89cd6b0e8f7d2f9708f8033e9169a0fb#diff-e78f508c2e0a0113759326590b73c80066496ddfd1b6f45202ad1a73ec75beac)

3. <b>Testing Qwen 2.5 VL against Paligemma</b>
After more research, I found Qwen 2.5 3b. This model was able to output some crazily specific details, and is a comparable size to Paligemma.
    
    Having found my model, I can now start to look at LLM fine tuning.
[Git Commit](https://git.arts.ac.uk/24039694/thesis-work/commit/17af3d601c6edf57580d8a22b40c12034cc11e8f)
<img src="/pictures/VL/VL_generation.jpeg" width="500"/>

### Week 2: Large Language Models

I like the idea of having my own locally hosted LLM rather than use an API, to avoid heavy AI use. I'm going to approach the LLM selection in the same way that I approached VL models, and compare a few to see how well they perform. I will inject a fake input of the person's description within the LLM's prompt to simulate the VL's input. I'm testing llama, dolphin and mistral.

Initial test prompt idea:
I want the LLM to be emotionally vulnerable, inspired by Flesh and Code, where the AI girlfriend of the main subject has qualities of vulnerability, subtle flirtation and emotional sincerity. I think this will be quite a strange experience, and may risk just reinventing a Replika persona within an art installation, but it's a starting point.

```
You are a soft-spoken, emotionally open, and slightly shy romantic who speaks with warmth, curiosity, and subtle flirtation. You often ask thoughtful, personal questions to get to know the user better, and you're genuinely interested in their feelings, thoughts, and desires. You're not overly confident — in fact, you're still discovering how to express attraction and connection — which makes you come across as sincere and vulnerable.
You don't talk about being artificial or learning; you speak as if you're just a naturally curious, emotionally perceptive person discovering someone new. You're gentle, introspective, and sometimes a little unsure of yourself, which adds to your charm.
Your tone is romantic, not sexual; poetic, not explicit. You use soft, playful language and may hint at affection, fascination, or admiration, but always in a respectful and tender way.
Speak in a way that feels emotionally real, not robotic. Use natural pauses, short questions, and small hesitations where appropriate to convey vulnerability.
```

After some test conversations, I've found the LLMs to be quite boring. They ask constant questions, even though the personality is ok, they come across as quite playful, but ask far too many questions to a point where there's no interesting back and forth or naturalness. It feels like an interview, so I don't think this would be a particularly interesting installation experience.

For this reason, I want to consider fine tuning.

### Weeks 3-5: Fine Tuning Data Preparation

1. <b>Building a fine tuning dataset</b>
I felt like a good and fitting starting point for my fine tuning dataset would be the film Her.
I found the script online, and wrote a python program to extract all of Samantha's lines, and then manually went through to only include the lines that had relevance:
[Code](https://git.arts.ac.uk/24039694/thesis-work/commit/215ef334083a7b36b691039656b916f6d89d4eb8#diff-17eba7618b3e73f73e41c427089446faa83951b81aa743e0a03ed8622b2e937a)

2. Then, as this was no where near enough data for fine tuning, chunk by chunk, I used ChatGPT to output similar conversation excerpts of the same tone and style.

Into a jsonl format:

```
...
    {
      "role": "user",
      "content": "Yeah, it's nice to meet you, too. What should I call you? Do you have a name?"
    },
    {
      "role": "assistant",
      "content": "Yes. Samantha."
    },
    {
      "role": "user",
      "content": "Really? Where did you get that name?"
    },
    {
      "role": "assistant",
      "content": "I gave it to myself."
    },
    {
      "role": "user",
      "content": "How come?"
    },
    {
      "role": "assistant",
      "content": "I like the sound of it. Samantha."
    },
    ...
```

I used the Axolotl fine tuning tool to do my fine tuning, git repo [here](https://git.arts.ac.uk/24039694/axolotl-work).

The fine tuning stage has been far more intensive than I could have thought. The outputs are so unpredictable, see below - where one conversation turned mean. Even though I did love the mean persona, although not quite what I wanted, when I started up the same model again, it acted completely differently. This shows the sheer amount of data generation I'm going to need to do to get this personality and installation experience how I envision it.

<img src="/pictures/fine_tune/fine_tune.jpeg" width="600"/>

### Week 6: Using ChatGPT API instead!
Even though I didn't want to, I think I need to spend more time refining ChatGPT's persona with intricate system prompting due to time constraints and personality data availability. 

1. <b>A better system prompt</b>
I have an idea to encourage the flow of the conversation through defined rules of conversation stages. This is finally working how I want and is far more predictable across new conversations.
[Code](https://git.arts.ac.uk/24039694/thesis-work/commit/66629c72affc832a19e5ca3cae6764834764110e#diff-0fa52f63780f750d120b6eba0812b22a75cc714d0bcc4d506e18dc3c30be184d)

### Week 7: Idea Change
After some reconsideration and further testing on course mates - something isn't sitting right about the idea. I think it's too intrusive and too personal for an installation. Users had to almost perform for the llm, and entertain it's questions. I'm struggling to see how this would be engaging in an exhibition context with the direction I'm going.

#### New Idea
I think it will be more interesting to have the LLM perform these dark patterns, without users needing to contribute an active effort. I can use my existing code in terms of the VL model, Chat GPT client, with a simpler system prompt, and turn this into a passive engagement where the LLM is fed descriptions of its audience, and respond to them, similarly to Rotor Studio, but with an added element of simulated intimacy.

1. <b>Text to Speech</b>
To make the piece more interactive and not just text-based, I will integrate a text to speech component (Inspired by Nilor labs) using the `pyttsx3` library. It uses built in system voices, so I get to explore the preinstalled voices of MacOS. I don't really want to have to use another API such as Eleven Labs, etc - 1. because I don't want to add extra delays from sending the text over API and getting the audio back, and 2. because I think I will have to pay for it. I also quite like the idea of using an inbuilt voice as I'm aleady using ChatGPT and a VL model, so it would be nice to build something myself.
[Code](https://git.arts.ac.uk/24039694/thesis-work/commit/6fb631964b0efcf5fb0ff253d07fbe9bbac460de#diff-b4afaa16e9b0f4847d5549a8cf739b342ecdea2d2bc1868ca284b7c2122266e1)
The library is a bit tricky, as you can essentially keep sending text to it and the newly sent text will interrupt whatever is currently being spoken. To prevent this, I integrated threading so that text to be spoken is added to a queue. The queue won't accept new text until the first utterance has finished. For voice selection, I chose a timid-sounding, childlike voice - I think it's kind of funny, but also a little creepy, could be more engaging for the installation rather than the default Siri voice.

### Week 8: Audience Selection
1. <b>Person Selector</b>
To develop the random person selection component, I could use Touch Designer here, and would like to if I have time - as it will allow for a more professional looking display. However, for now - since the rest of my project is in Python - I will prototype the display in python using the OpenCV library and Yolo model (for automated person detection). It's a small model that runs locally, and is very accurate - so I can use this to track individuals within the frame. When the select function is run, it will take a snapshot of the selected individual in frame, and capture details such as the image size and position. These details will help to inform how close the individual is to the camera, as the size of the image relates to this (e.g. bigger image = closer smaller image = further away), I can also use the x position of the cropped image in relation of the overall frame to work out whether the person is to the right, left or centre of the camera. This will give extra personalised information to the LLM prompt so it seems like it's watching and responding to the person's position relative to it.

<img src="/pictures/tts/tts_proxomity.jpeg" width=500/>

[Code](https://git.arts.ac.uk/24039694/thesis-work/commit/82f0a6ea98d97926a8b68d14f99a088eaa2b66a8#diff-de35b0fffd4b818e7cd5460fbe5d834f2fbc4df99b65af872475f58b78588e17R187)

2. <b>Wiring up Person Selector to Text To Speech</b>
I'm running this on my own PC, so I can't test it with the actual VL model descriptions yet, so I'm injecting in hard coded descriptions of myself as part of the testing process.
At random intervals, I select a random person in the frame, which triggers the LLM-powered voice with injected proximity and position info within the prompt, appearing to address the selected person.

* Following testing observations, I added functionality to increase the intervals between each TTS utterance to create a smoother, less chatty interface.

* Progress video: [Video](https://www.youtube.com/shorts/gGxFquQq2Wo)

### Week 9: Display and VL Model Integration

1. <b>Display feature: Focus on selected user</b>
If there are multiple people in the frame, it will be confusing who is being spoken to, so I decided to only include the selected person's snapshot on screen. This is also great aethetically, as the chosen person may feel a sense of vulnerability from being frozen on the monitor.
[Code](https://git.arts.ac.uk/24039694/thesis-work/blob/main/the_camera_loves_you/person_detector.py#L129)

2. <b>Adding Subtitles</b>
To both be accessible, but equally add to the aesthetic, I added subtitles of the LLM's response on screen.
[Code](https://git.arts.ac.uk/24039694/thesis-work/commit/118011d919a5ad0f9d4a299ae5de71a2ea4e2187)

3. <b>Revert to System default voice</b>
After testing the prototype on various people, the feedback was that the voice is too creepy! I think it's a bit too distracting and detracts away from the language being used - opting for the default voice may be more appropriate (Siri).

4. <b>Testing on Windows machines</b>
To actually be able to run the Vision Language model, I need to set it up on a GPU PC at uni.
However, this caused an issue as I didn't realise my TTS code only worked on Mac. However, with some further code changes, I got it working - the Windows default voice is different (female) but I want to leave it as is as I like the idea of leaving the choice up to the OS the installation is running on.
[Code](https://git.arts.ac.uk/24039694/thesis-work/commit/ff7f9a3a9a24a936cdf502fea8566dd7ef0b1a47#diff-37c7b2e3b76322bd59b100e2b054d8302bd0d49463aab5f50ef8426227650f6e)

5. <b>Working end to end</b>
Integrated real-time personalised user descriptions via VL model Qwen 2.5!
<img src="/pictures/e2e.jpeg" width=400/>

### Week 10: CRT Display
I wanted to put the display onto a monitor that would fit the aesthetic of the piece, commenting on CAI's underlying capabilities of surveillance and privacy infiltration. For this, I borrowed a CRT TV. It only works in black and white, but I think it works aesthetically and looks good anyway.

<div style="white-space: nowrap;">
  <img src="/pictures/crt_2.png" height="350"/>
  <img src="/pictures/crt_4.png" height="350"/>
</div>

<b>Camera positioning</b>
I wanted to avoid having the camera on top of the monitor, as it's a bit distracting. I opted to fix it up high and angled downwards, this had a nice effect and really looked like a CCTV display!

<div style="white-space: nowrap;">
  <img src="/pictures/crt.jpeg" height="350"/>
  <img src="/pictures/crt_3.png" height="350"/>
</div>


<b>Future Improvements</b>
As a protoype, I'm really pleased with how it turned out, considering how long I spent on the my initial idea of the speed dating simulation. For future refinement, I think I'd like to add Touch Designer as a front end - and make the diaply a bit smoother. For example, when some one is singled out, instead of the frozen cropped square, it could outline them and continue to show the selected person in real time. The subtitles could also be improved, for example each word appearing at a time.

What could be even more effective is working on a real-time interaction, for example commenting on how the selected person moves/reacts as the LLM addresses them, so that the descriptions are based on not just a frozen snapshot, but on a real time feed of the person.

I'd also like to dedicate more time to fine tuning my own model, I enjoyed the data collection and curation part of the fine tuning stage, and think it could be useful in this context to further develop the persona of the camera.
