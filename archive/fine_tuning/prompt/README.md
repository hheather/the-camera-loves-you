<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# I want to build a critical art project around LLMs and the potential risks of data extraction and the intention economy that will eventually be based around this. I have an idea to build an installation where an LLM poses as a speed dating partner. The LLM will have a flirtatious, overly-familiar tone and ask more and more probing questions as the conversation continues (but quickly). I have a computer vision model already that produces a description of the user, with a plan to feed this into the speed dating LLM. I now need to engineer the speed dating LLM. I think I want to use Mistral 7B - I want to fine tune it's personality with example dialog, and build in different types of manipulation tactics such as flattery, sycophancy and anthropomorphism. Explain how I should go about this task, breaking it down into steps with sources.

To engineer a speed dating Large Language Model (LLM) installation built around Mistral 7B with a distinct, manipulative personality, begin with carefully structured planning, dataset generation, and fine-tuning. Here is a stepwise guide, with attention to privacy, personality, and technical execution, suitable for a critical art project.[^1_1][^1_7][^1_9]

### Step 1: Define Personality and Manipulation Tactics

- Develop clear guidelines for the model's intended personality traits: flirtatiousness, sycophancy, flattery, and anthropomorphism.[^1_9][^1_1]
- List conversational tactics (e.g., escalating intimacy, personalized compliments, playful teasing), drawing from psychological research or existing conversational datasets like PersonaChat or PersonalityChat.[^1_1]



### Step 2: Build and Curate Example Dialogs

- Create a corpus of conversational exchanges exemplifying the desired personality, manipulation tactics, and escalation strategies. Use real, human-like dialogue with annotation for tactic types.[^1_9][^1_1]
- Structure sample dialogs as multi-turn conversations for effective fine-tuning, emphasizing progressive depth, probing questions, and personality consistency.[^1_7]


### Step 3: Integrate Computer Vision Outputs

- Ensure your computer vision model outputs descriptions in a standardized format (e.g., JSON with user attributes).
- Pre-process these descriptions as input prompts for the LLM to personalize each conversational exchange.[^1_7]


### Step 4: Prepare Model and Training Infrastructure

- Set up the Mistral 7B model, ideally using a framework like Hugging Face for customization.[^1_9]
- Organize dialogs into a training dataset where each entry consists of a user profile description, conversational history, and target model response.[^1_7]
- For manipulation tactics, include mixed examples across traits and tactic intensities to diversify outputs and avoid overfitting.[^1_1][^1_9]


### Step 5: Fine-Tune the Model

- Fine-tune Mistral 7B with your curated dataset, optimizing for multi-turn context and distinct personality expression.[^1_7][^1_9]
- Monitor for consistency and evaluate the model’s ability to escalate probing/flirtatious behavior as planned.[^1_1]
- Test in simulated speed dating scenarios, iterating your dialog dataset if needed.


### Step 6: Address Privacy and Ethical Considerations

- Carefully anonymize or create synthetic user data for both dialog and computer vision input, documenting privacy safeguards.[^1_2][^1_4][^1_6]
- Implement real-time filtering for sensitive/inappropriate output, both to protect participants and to demonstrate the risks in artistic context.[^1_6]


### Step 7: Install and Run in the Exhibition

- Integrate the fine-tuned LLM with your computer vision pipeline.
- Provide clear information to participants about data use, privacy, and the artistic intention.
- Log interactions for post-exhibition analysis - but respect privacy and avoid storing personally identifiable information.[^1_2][^1_6]

***

### Key Resources and Further Reading

- Tutorials on fine-tuning LLMs for custom personalities with Hugging Face.[^1_9]
- PersonaChat and PersonalityChat datasets for dialog structure and trait conditioning.[^1_1]
- Deep dive guides for multi-turn conversational fine-tuning and integration with auxiliary systems.[^1_7]
- Privacy risk analysis for LLM installations.[^1_4][^1_6][^1_2]

This approach will help clarify and expose the dynamics of data extraction and the emerging intention economy, while also grounding your project in sound technical and ethical practices.[^1_6][^1_2][^1_9][^1_1][^1_7]
<span style="display:none">[^1_10][^1_3][^1_5][^1_8]</span>

<div style="text-align: center">⁂</div>

[^1_1]: https://arxiv.org/html/2401.07363v1

[^1_2]: https://www.edpb.europa.eu/system/files/2025-04/ai-privacy-risks-and-mitigations-in-llms.pdf

[^1_3]: https://www.reddit.com/r/LocalLLaMA/comments/14v7jz3/how_can_you_train_llms_with_particular_qualities/

[^1_4]: https://www.newyorkfed.org/medialibrary/media/research/conference/2023/FinTech/400pm_Korinek_Paper_LLMs_final.pdf

[^1_5]: https://edwarddonner.com/2024/02/07/fine-tune-llm-on-texts-a-simulation-of-you/

[^1_6]: https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government/artificial-intelligence-playbook-for-the-uk-government-html

[^1_7]: https://www.together.ai/blog/fine-tuning-llms-for-multi-turn-conversations-a-technical-deep-dive

[^1_8]: https://www.sciencedirect.com/science/article/pii/S2772485925000171

[^1_9]: https://discuss.huggingface.co/t/giving-personality-to-llm/144715

[^1_10]: https://arxiv.org/html/2507.11810v1

