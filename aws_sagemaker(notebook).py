## Tab 1
# !pip install sagemaker

## Tab 2
import sagemaker
import boto3

sess = sagemaker.Session() ## So by default whatever is the session we will be able to get it

# sagemaker session bucket -> used for uploading data, models and logs
# sagemaker will automatically create this bucket if it not exists
# If u want to upload data, upload a custom data or download the huggingface model in this particular s3 bucket and then probably retrieve
# from that or use from that we can actually do that.
# sagemaker will automatically create bucket if it not exists.

sagemaker_session_bucket = None
if sagemaker_session_bucket is None and sess is not None:
    # set to default bucket if a bucket name is not given
    sagemaker_session_bucket = sess.default_bucket()  # If the session is not there i m going to go ahead and create the default bucket

## And this bucket will specifically be used to upload any custom data, training data, models after the inferencing and multiple things.

## Role Management
## Once we are using AWS Sagemaker to execute any kind of code specifically by using the services of AWS Sagemaker we really need to provide the 
## role access and all
try:
    ## Once the role is setup
    role = sagemaker.get_execution_role()
except ValueError:
    iam = boto3.client("iam") ## Setting up our IAM user
    role = iam.get_role(RoleName='sagemaker_execution_role')['Role']['Arn'] ## It will pickup those roles which are configured with this jupyter notebook
    ## It will be setup in our role and from that we will take our ARN number
    ## This is how we specifically identify the unique role that we are probably trying to give

session = sagemaker.Session(default_bucket=sagemaker_session_bucket) ## This will be the default parameter specifically required
print(f'sagemaker role arn:{role}')
print(f'sagemaker session region:{sess.boto_region_name}')

## The role is the default role the domain has created w.r.t the user and then region us-east-1

## Tab 3
from sagemaker.huggingface.model import HuggingFaceModel

# Hub model configuration <https://huggingface.co/models>
hub = {
    'HF_MODEL_ID':'distilbert-base-uncased-distilled-sqad', # model_id from hf.co/models
    'HF_TASK':'question-answering'                          # NLP task you want to use for predictions
}
## At huggingface hub u definitely have a lot of models which can be probably used for multiple usecases.

# create Hugging Face Model Class
huggingface_model = HuggingFaceModel(
    env=hub,                                       # configuration for Loading model from Hub
    role=role,                                     # IAM role with permissions to create an endpoint
    transformers_version="4.26",                   # Transformers version used
    pytorch_version="1.13",                        # PyTorch version used
    py_version='py39',                             # Python version used
)

# deploy model to SageMaker Inference
predictor = huggingface_model.deploy(
    initial_instance_count = 1,  ## Bcoz i require only one instance
    instance_type = "ml.m5.xlarge"
)

# example request: you always need to define "inputs"
## The model which we are using above requires input data to be in this format
data = {
    "inputs": {
        "question": "What is used for inference ?",
        "context": "My Name is Philipp and I live in Nuremberg. This model is used with sagemaker for inference."
    }
}
## Just using an example so that more charges should not incurr

# request
predictor.predict(data)

## When we execute this code it will take 5-10 minutes to deploy into this and then u will get ur endpoint

## Tab 4
## How does an endpoint look like ??
# - Go to ur AWS Sagemaker studio, on the left sidebar we have Deployments click on that, under deployments we have 'Endpoints' click on it.
# - There u will be able to see the endpoints which u have.
# - Click on any particular endpoint(once we deploy it that endpoint will be created).
# - Below when u click on any endpoint we have 'Test Inference' bar ---> here we can test the inferences. Click on it.
# - Content Type selected by default will be: application/json.
# - Under this under JSON header we have a textbox asking us to send the body of the invoke endpoint as json format.
# - How u are giving inputs in the above code is ur entire body.
# - Enter the body there and then click on send request we should be able to get our output.

# - There we also have multiple options like Auto-Scaling, u can scale to whatever things u basically want based on the charges.
# - Under Variants there u have some other info like ur Variant Name and instance type.

# - U can use this endpoint anywhere in ur code wherever u want as per ur requirement.
data = {
    "inputs": {
        "question": "What does Shubham like ?",
        "context": "My Name is Shubham and I teach data science."
    }
}

## Tab 5
predictor.predict(data)  ## Here the answer will be 'data science'.

## Tab 6
data = {
    "inputs": {
        "question": "What does Shubham teach ?",
        "context": "My Name is Shubham and I teach data science."
    }
}
predictor.predict(data)  ## Here the answer will be 'data science'.