## Life Cycle of a Gen AI Project in Cloud
- 1st Step: Defining the usecase. What kind of usecase ?? These usecase can be a RAG application, Text Summarization, Chatbot, so based on different different usecases that actually depends on ur requirements, ur company requirements ---> So this is the first step u really need to define the usecase that u are specifically doing.
- We take this entire usecase module into the scope part ---> In generic terms.
- Once u define a usecase like i m going to probably develop a RAG application in that im going to definitely use vector databases, i may have lot of PDF files, i also need to convert that into a vectors and store it in some kind of vectorstore db, so some kind of usecase u really need to define and all the requirements that is required in that particular usecase.

- 2nd Step: Choosing the right model --> Here there are two different things into which u can split this: 1. Whether u are using some kind of foundation model and solving the usecase(1 category) 2. Whether u want to build ur own custom LLM.
- Foundation models are already those larger models like: Open AI, Llama 2/Llama 3, u have Google Gemini, these are huge foundation models. In most of the generic usecases u can use those foundation models and u can solve the usecase itself.
- w.r.t this foundation model we can also go ahead and further do finetuning.
- I have a foundation model i m using this to solve a bussiness usecase and on top of it to make this foundation model behave well for my own custom data i can use LORA, QLORA techniques and i can probably finetune these kind of models.
- Custom LLM: It is nothing but building ur LLM from scratch. --> (Requires lot of resources). There we also have to take care of model hallucinations.

- After this there are main three tasks that u do after going forward:
- 1st Task: U can specifically use prompt engineering and solve a usecase.
- 2nd Task: We can probably do fine-tuning. --> With the help of fine-tuning also u can develop ur own custom llm model.
- If u are creating LLM model from scratch another method which u can use is: Training with Human Feedback(One of the very important steps that is basically used while u are training ur LLM models)
- All these come under 3rd step.

- Final 4th step: Evaluation ---> Basically used to see how ur model is performing by performing all these particular steps.
- There are also different different performance metrics which we can probably use/follow.

- Step 3 and 4 we will combine and say something like it is: Adapt and Align Modules.

- Let's say ur performance metrics is increasing and its saying that ur model is ready.
- Now it comes to the deployment part:
-  w.r.t deployment part i would specifically say, deployment further u need to do integration with many different different applications(Application Integration).
- And here what we do is that we specifically perform two major steps: 1. We optimize and deploy models and this deployment is specifically done for inferencing and here is where most of ur cloud platforms, LLMops is used. Different different inferencing techniques are there: One technique where we have a platform which is called 'Groq' and it uses an inferencing technique which is called LPU.
- Good idea: U should know multiple ways of inferencing. At the end of the day multiple models u create but if the inferencing is not fast u definitely cannot use those things.
- LLMops --> To make ur inferencing good. Multiple platforms we will be using to make this inferencing good.
- We will use clouds like: AWS, Azure, GCP and then will see what all services they have provided probably for the inferencing purpose. Initially our focus will be on AWS.

- 2nd Step After we do the deployment: We build LLM powered application ---> Bcoz ur integration is done, ur API is created and now its all abt how well u can actually build the solution and solve different different usecases and all.


## Note:
- NVIDIA NIM already completed, refer to previous repos.