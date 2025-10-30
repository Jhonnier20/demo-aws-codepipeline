#!/usr/bin/env python3
import os

import aws_cdk as cdk

from demo_aws_codepipeline.demo_aws_codepipeline_stack import DemoAwsCodepipelineStack


app = cdk.App()
DemoAwsCodepipelineStack(app, "DemoAwsCodepipelineStack")

app.synth()
