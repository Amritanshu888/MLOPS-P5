## AWS Sagemaker
- AWS sagemaker is a service in AWS where u can probably complete the entire lifecycle of a data science project or an AI project completely along with Mlops and deployment.
- In AWS console page search for AWS sagemaker click on it, on the left side bar go ahead and click on Getting started.
- AWS Sagemaker: Amazon SageMaker provides machine learning (ML) capabilities that are purpose-built for data scientists and developers to prepare, build, train, and deploy high-quality ML models efficiently.

- On the left sidebar under "Admin Configurations" we have Domains click on it, there u click on "Create Domain" ---> U will get two options: 1. Set up for single user(Quick setup) 2. Set up for organizations.
- Right now we are doing it for a single user, select the "Set up for single user(Quick setup) --> Here u will be able to automatically get a:
- 1. New IAM role with AmazonSageMakerFullAccess policy.
- 2. Public Internet access and standard encryption.
- 3. SageMaker Studio - New, and SageMaker Studio Classic integrations.
- 4. Sharable SageMaker Studio Notebooks.
- 5. SageMaker Canvas
- 6. IAM Authentication.

- So each and every thing by inbuilt it will be providing u this entire environment where u will actually be able to the coding.

- After selecting this below u click on: "Setup"
- Ur domain will be getting created.
- Once its created click on ur domain, u will be able to see that by default it will be creating a user, u can add any number of users there by clicking on "Add User" on the top right. We can add users based on organization u are specifically working --> let's say u want to provide access to multiple users in the same domain itself u can provide it. As soon as u provide the user access also there is one very important thing that u will be able to see and i.e the user information over here and along with this with users u will be getting a launch button.(Personal apps will be there like: Studio, Canvas, TensorBoard, Profiler) --> through this u will be able to access Canvas, TensorBoard, Profiler, Studio and we are just interested in working on with this studio so click on it.
- We will get a studio completely which will actually provide u the entire ecosystem w.r.t any kind of development that u need to really want to do.
- There u will see jupyter lab is there.
- If u want to work with Prebuilt and automated solutions there we have: JumpStart(Quickly deploy, fine-tune, and evaluate pre-trained models), Model Evaluation(Evaluate LLMs for model quality and responsibility), AutoML etc.
- We will get this entire ecosystem.
- There u just click on this JupyterLab, on the top right we will click on "Create JupyterLab space", Create JupyterLab space dialog box will open, there for name we will just write "testdemosagemaker" sharing we have two options: Private, Share with my domain, we will select "Private" and then click on Create Space.
- Here first of all it will ask u to select an instance, multiple instances u can probably select, based on different different instances we have different different price.
- If u are working for a company based on the requirement u can select instance.
- To see the pricing: Search for AWS Amazon Sagemaker pricing. There: vCPU --> Number of core GPU's it is providing, Memory, and charges will be with per hour rate(for using this particular instance).
- In instance under Fast Launch we are taking: ml.m5.2xlarge
- There under Space Settings we have storage in GB we will keep it up as: 10 GB
- Now then on top left we have a button: "Run Space" click on it
- Once its clicked my entire environment will be ready.
- Once its created there u click on: Open JupyterLab
- Once its loaded the first step: Click on settings --> theme ---> select JupyterLab Dark.
- Here u have options: Options for Notebook, For Console, and other.
- Under notebook we will just go and select "python". ---> This will open us our notebook.

- Then we will start writing code in the notebook: aws_sagemaker.ipynb