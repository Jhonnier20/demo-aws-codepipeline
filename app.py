#!/usr/bin/env python3
import os

import aws_cdk as cdk

from demo_aws_codepipeline.demo_aws_codepipeline_stack import DemoAwsCodepipelineStack


app = cdk.App()
DemoAwsCodepipelineStack(app, "DemoAwsCodepipelineStack",
    env=cdk.Environment(account='160637490955', region='us-east-1'),
)

app.synth()
