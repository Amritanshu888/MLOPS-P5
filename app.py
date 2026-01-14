import boto3  ## boto3 is used to invoke the foundation model
import botocore.config
import json
from datetime import datetime ## Why --> Bcoz i really want to create all my txt file in a way where i consider the current time 

def blog_generate_using_bedrock(blogtopic:str)->str:
    prompt= f"""<s>[INST]Human: Write a 200 words blog on the topic {blogtopic}
    Assistant:[/INST]
    """
    ## INST opening and closing are one of the keywords that we specifically use for llama models.
    ## For body: Go to amazon bedrock --> Getting Started ---> Providers ----> Below u have multiple foundational models with there model id's.
    ## There only along with model_id we have details about how the body should be there, copy and paste that.
    ## Body contains a certain set of parameters that i need to set it up
    body = {
        "prompt":prompt,
        "max_gen_len":512,
        "temperature":0.5,
        "top_p":0.9
    }
    ## Now with the help of boto3 i will call this foundational model that is my: meta.llama2-13b-chat-v1
    try:
        bedrock = boto3.client("bedrock-runtime", region_name="us-east-1", 
                               config=botocore.config.Config(read_timeout=300, retries={'max_attempts':3}))
        
        response = bedrock.invoke_model(body=json.dumps(body), modelID="meta.llama2-13b-chat-v1")

        response_content = response.get('body').read() ## We are going to read this specific response
        ## Once i read that particular data i will just go ahead and load this w.r.t my response_content
        response_data = json.loads(response_content) ## As u load the response content we will store it in my variable
        print(response_data)  ## Whatever printing that we are specifically doing AWS lambda makes ensure that all the logs will be logged in the cloud watch log --> Advantage of AWS lambda as u will be able to see that

        ## This response will be having a variable
        blog_details = response_data['generation'] ## Whatever response(blog) our model is giving it is basically stored in this key variable which is 'generation'
        return blog_details
    except Exception as e:
        print(f"Error generating the blog:{e}") ## Display the error
        return "" ## return it with a blank string
    
## Above is the function that will be generating the blog

def save_blog_details_s3(s3_key, s3_bucket, generate_blog): ## generate_blog --> Ur blog generated will be the body
    ## I m saving the blog in this particular b3_bucket name "s3_bucket" with this file name "s3_key"
    s3 = boto3.client('s3')

    try:
        s3.put_object(Bucket = s3_bucket, Key = s3_key, Body = generate_blog)
        print("Blog saved to s3")
    except Exception as e:
        print("Error when saving the blog to s3")    



## Note: When u go inside ur lambda function by default it has a built-in function that is: lambda_handler so lets just define it
# Bcoz my API gateway whenever it sends any post event it will be captured from this particular trigger and it will hit this 
# particular function first which is 'lambda_handler' so we have to capture this event along with the context and then we can
# probably retrieve whatever query we are specifically giving. Like above we are giving 'blogtopic' right, that 'blogtopic' will be
# captured in this specific event(this is our plan).

def lambda_handler(event, context):
    # TODO implement
    event = json.loads(event['body']) ## Whatever post request we are sending it will be available in the body key itself
    ## Inside this 'body' i will be giving in a json format where my blog topic will be in this particular variable name: 'blog_topic'
    blogtopic = event['blog_topic'] ## Keeping a key called as blog_topic
    ## Here if i write 'blog_topic' = 'Machine Learning' i should be able to get this.

    generate_blog = blog_generate_using_bedrock(blogtopic=blogtopic)

    if generate_blog:
        ## We are going to save this blog into our s3 bucket --> Why ?? --> I will be able to save it in a txt file --> So i will be able to access it whenever i want
        current_time = datetime.now().strftime('%H%M%S')
        s3_key = f"blog-output/{current_time}.txt" ## This will be my txt file that would be saved in my S3 bucket
        s3_bucket = 'aws_bedrock_course1'
        save_blog_details_s3(s3_key, s3_bucket, generate_blog) ## Ur generated blog is in this 'generate_blog' variable.
    else:
        print("No blog was generated")

    ## w.r.t lambda handler i should be returning something bcoz once the execution is done just for my verification i will be returning
    return {
        'statuscode':200,
        'body':json.dumps('Blog Generation is completed') ## Just to get me a message
    }    

