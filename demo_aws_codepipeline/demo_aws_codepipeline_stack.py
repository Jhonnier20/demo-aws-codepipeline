from aws_cdk import (
    Stack
)
from aws_cdk.pipelines import (
    CodePipeline,
    CodePipelineSource,
    ShellStep
)
from constructs import Construct

class DemoAwsCodepipelineStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        cicd_pipeline = CodePipeline(
            self, 
            "demopipeline",
            synth=ShellStep(
                "Synth",
                input=CodePipelineSource.git_hub("Jhonnier20/demo-aws-codepipeline", "main"),
                commands=["pip install -r requirements.txt", "cdk synth"]
            )
        )