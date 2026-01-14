## End to End Usecase Using AWS Cloud
- We are going to generate an amazing end to end generative ai applications using various services that are present in AWS cloud.

## Usecase: Blog Generation
- Initially we will try to create an API(Postman API) --> We will be using Postman to hit this specific API with some specific body, and that body can include: Query(query from the user like what blogs we need to probably generate), and as u know in AWS in order to create API's we use Amazon API Gateway. As soon as we trigger this particular API it is going to hit our lambda function.
- What is Lambda Function ??
- This lambda function in turn will be interacting with Amazon bedrock.

## Amazon Bedrock
- Here our all the foundational models will be available, like amazon has all the different differnet foundational models available like llama3, llama2, it also has claude, anthropic.

- This lambda function will be responsible in taking up the query, hitting this particular foundational models and getting back the response, once we get the response in this particular case it will be our entire blog like 200-300 words and finally what we are going to do is that we are going to take that specific blog and save it within AWS S3 in the form of text file or any kind of files, we can also convert that into a PDF file and save it in Amazon S3 with the recent timestamp.


- Go back to your AWS account, console home page, go to AWS bedrock(for foundational models are available in it). Once the bedrock gets loaded click on "Get Started", there under foundation models u will have the list of models, lets say among those list of models i click llama 3 we will get the details , there under meta examples we will have multiple examples of code we can open it in the playground by clicking there.

- First step before we start this is that on continuing the same page as above on the left sidebar we have a option of "Model Access" click on it. As per different different regions u have the access to different different models. In region if u select us-east-1 u will have granted access to multiple models which will be listed below. For Anthropic model access will not be provided for this u have to enter the usecase details required.
- To get the access there on top right u have a button "Manage model access" click on it, select which all model u specifically want to get access and just go and click on save changes.
- Further we will see how to invoke this model.

## Lambda Function
- Open it from the AWS console.
- AWS Lambda: Run code without thinking about servers or clusters.
- Instead of AWS Lambda i can also use an EC2 instance in AWS and then probably setup all the things, install all my requirements, setup all my libraries, develop my entire application and then probably with the help of API gateway i can probably interact with that and within that EC2 instance i will try to invoke my AWS bedrock.
- That also we can do, but right now we are using AWS lambda.
- AWS Lambda is a computer service that runs ur code in response to events and automatically manages the compute resources, making it the fastest way to turn an idea into a modern production, serverless applications.
- Suppose if i hit an API this is going to get triggered and then it will go ahead and call the AWS bedrock.

## Benefits of Lambda
- No need for managing servers.
- Automatic scaling.
- Pay-as-you-go pricing.
- Performance Optimization.

- From the AWS console open ur "AWS Lambda".
- On the left sidebar, click on Functions, here u can create multiple functions, already created functions will be there, there on top right click on "Create Function" --> It will ask u to choose one of the following options to create your function: 1. Author From Scratch 2. Use a blueprint 3. Container Image. Choose any one as per ur needs. We are selecting "Author From Scratch" for now.
- Under Basic information enter the function name(enter the name that describes the purpose of your function) we give name like : "awsappbedrock" --> This is our lambda function name. Runtime we will select as Python 3.12(to make ensure i have the recent updated python). Architecture : x86_64. Then below click "Create function".
- Ur awsappbedrock function will get created, there we have options like Layers, Add trigger, Add destination.
- My main aim is as soon as i create an API gateway, bcoz i need to hit the API then only this function should get triggerd. Inside this function i will write my entire code how to invoke the aws bedrock foundation models and all.
- There if u go down u will be able to see some things like: Code, Test, Monitor, Configuration, Aliases, Versions.
- Go and click on "Configuration" there u can see there is some timeout configuration that u can probably give.
- There are some environment variables which u can give it over here. (.env file --> Secret Keys that we create), here also u can write ur api keys down and call it from the code in the function.
- Under configuration only we go to "General Configuration", and edit few things like Timeout we will keep to 3 minutes, and then save the changes.
- Under code we will write our whole code(initially write in vscode and then copy and paste over here).
- Note: The project code i have to put it in my lambda function.

## Getting Model IDs
- Go to amazon bedrock --> Getting Started ---> Providers ----> Below u have multiple foundational models with there model id's.
- Model which we are specifically using is Llama 2 Chat 13B, below this under API request we will get the modelID:           "meta.llama2-13b-chat-v1", along with this we have few more things like: contentType which is application/json, accept:application/json, body: The prompt which i will put over here. --> What are the other information that u provide w.r.t the body.
- Similarily we have the same details for the other models which are present over there.
- For each and every model we should be able to get how the API request should be --> this we will get from AWS bedrock itself.


## Moving Ahead
- Copy and paste the same code from app.py in the AWS Lambda function 'Code Section' --> This code will basically be my entire lambda function.
- After pasting on the top of the code section u click on 'Deploy'.
- Once its deployed i can go ahead and create my API gateway and all.
- This lambda function requires a recent version of boto3.
- But the default version of boto3 available in this lambda function is the older one.
- What to do inorder to have new boto3 library installed ??
- Create a folder which is called as boto3_layer, go into that folder directory, my lambda function requires a new version of the boto3 installed, whenever we open a lambda function by default an older version is there, in the older version of boto3 u didn't had AWS bedrock and all the foundational models so what we need to do is that we need to update the packages w.r.t the boto3.
- How do u do that ??
- Create a folder other than boto3 named as python, inside this python what i have done is that i have installed a library which is called as boto3.
- How can u install a library inside a folder ??
- In terminal if u write: pip install boto3 -t python/    ---> python is the folder name here
- What it is going to do is that the entire boto3 library will get installed inside this particular python folder.
- And once this folder is created what i can do is that i will go to this particular folder and i will make a zip file u can compress this particular file and make a zip file and u can name anything. Name which we will give : boto3_layer.zip
- If u want to install any packages in lambda first u have to create a python folder, install all the packages that u want, like suppose u want to install pandas inside this python folder in terminal u will write: pip install pandas -t python/  and then automatically the installation will take place and then u convert into a zip file, the zip file name can be anything but inside this zip file there should be a python folder with all the packages.

- In AWS lambda under code go down over there u will be able to see layers, there u click on "Add a layer" --> this basically says that if u want to add any kind of packages u can add it in the form of layer, here we have multiple types of layer like : 1. AWS Layers 2. Custom Layers 3. Specify an ARN. Select Custom Layers. Below this we have Your layers there u have "boto3_bedrock" --> This is the layer already created.
- Inorder to create the layers go to layers there and click "Create Layer" enter the layer configuration details like name: boto3updatedlayer and description i don't want, we have Upload a zip file option enabled there, click on upload and upload a zip file which u have "boto3_layer.zip".
- Under compatible runtime select : python 3.12, python 3.10, python 3.11 and then finally click "Create".
- Once this layer is created we can add this too my lambda function.
- This is just to make sure that all ur packages are upto date. --> Main reason of why we are specifically doing it.
- Once its created go to ur lambda function --> click create function ---> then go back to functions ---> u will have already created functions ---> select ur awsappbedrock function in that go to code below , go more below to layers, click on add a layer ---> there u select "Custom layers" under layers select the layer which u created just now: boto3updatedlayer version we select as 1 and then click on Add.
- As u click on add over here my layer will get automatically added to my lambda function.

- Ur code is ready, ur layer is ready, now we have to go ahead and create an API Gateway that will get triggered or integrated with my AWS lambda function and we will be able to trigger things.


## API Gateway
- Go to AWS Console Home page, there we have API Gateway click on it, so now we will integrate this API gateway with my lambda function, then whenever i trigger this particular API it should be hitting my lambda function which is in turn interacting with it.
- Click on "Create API" and there we choose an API type as "HTTP API" and click "Build". On next page under Create an API give an API name like "bedrockdemoapi" click on "Review and Create" go below on that page and click on "Create".
- Once i create this after that i will start adding routes we are adding routes for "bedrockdemoapi" click on "create", under Create a route we have two things: Route and method, there we will select POST request and for api u write /blog-generation and then go and click "create" so for the bedrockdemoapi we have a route : /blog-generation which is of POST request type.
- Select this POST there, here we have two options Authorization(Attach authorization): Authorizers protect your API against unauthorized requests.
- 2nd Integration(Attach Integration): We will select this to see the working of POST request. Then on next page again click on "Create and attach an integration" there on next page it will ask for "Choose an integration type" : Lambda Function
- There only under integration details we have choose an lambda function, choose the lambda function which u have created and then click on "Create".
- Once i create this here in route(in API Gateway) for post request u will be able to see that AWS Lambda is done.
- Important: Whenever we do a bigger project there is dev environment, q&a environment, production environment so similiar kinds of environment also u can create so for that on the left sidebar under deploy go to Stages there u click on Create.
- Under stage details, enter the values like stage name = dev and then go ahead and click create. Now inside this dev u will be able to see that u have something called as Invoke URL so to call my API this will be my URL so go ahead and on above we click on "Deploy". There in stages u select "dev" and then click on "Deploy" button. I will deploy this entire URL and this is the API that i have to specifically use for interacting with my Lambda function.

## S3 Bucket
- Note: Use the same name as used in the code which is "aws_bedrock_course1"
- Go to amazon s3, click on 'Create Bucket', enter the bucket name(same as above), go below and click on "Create Bucket".
- Note : aws_bedrock_course1 name is not accepted so use this name and also update the same in ur code(in lambda function) --> awsbedrockcourse1.

## Then Finally
- Go to ur lambda function, under code we update the s3 bucket name, now everything is ready finally we click on 'Deploy' present there only above code.
- Now for 'bedrockdemoapi' in AWS API gateway go to stages, there u select the 'dev' environment which u created above and u will get ur Invoke URL which is also ur API.
- Copy it.


## Postman
- Go ahead and open ur postman, create a new file, it should be a post request, enter ur url.
- In AWS API Gateway select ur 'bedrockdemoapi' for this api on the left sidebar go to routes which is under "Develop", there u will have the routes which u have created for this API, so there under "Route Details" we have: /blog-generation so this should be my url, go back to ur postman and there in front of ur url paste this: /blog-generation. Then i will select body there, so body will be w.r.t one key and if u see the lambda function what is the key name that i probably selected, open lambda function go to awsappbedrock there u go to code(to use the code u should deploy it also) --> over here u will see 'blog_topic' will be my key name, go to postman api there under body u write:
- {   "blog_topic": "Machine Learning And Generative AI" } after this click on 'Send' on top.
- If u face any error go to API Gateway or go to your lambda function, there u have configuration, under configuration we have general configuration, also along with configuration, code, test, versions we have something called as Monitor click on that --> inside this i can also see the logs and it will be available in the cloudwatch. There u click on "View CloudWatch Logs", and u will get my entire cloudwatch logs that u will be able to see. Inside cloudwatch on the left side bar under logs we have log groups click on that.

- How to go to log groups ??
- Go to monitor --> click on "view cloudwatch logs" ---> there on the left sidebar under logs we have log groups click on that to see it.

## Fixing access not provided error 
- Role that we have created for the lambda function we really need to change over here, in ur lambda function under configuration we have our role name click on it now within this particular role name we can provide further access to it. There after u open it under permissions we have permission policies where we can see access of only AWSLambdaFunction. On the right we have Add Permission click on it and there we select attach policies and there provide it the AdministratorAccess(u can provide different different access based on the company u are working). Here i will add this particular administrator access.
- U can see the blog in logs or in s3 bucket.
- Go to s3 bucket awsbedrockcourse1 ---> blog-output/ ---> open the txt file or just download it. See the txt file and u will get ur blog. 
