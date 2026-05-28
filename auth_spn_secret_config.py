# from pathlib import Path
from azure.identity import DefaultAzureCredential
from fabric_cicd import deploy_with_config,append_feature_flag

import argparse
# import os
append_feature_flag("enable_experimental_features")
# Commented out as no longer required from fabric-cicd v0.2.0 onwards for configuration based deployments
# append_feature_flag("enable_config_deploy")

parser = argparse.ArgumentParser(description='Process one variable.')
parser.add_argument('--Environment', type=str)
args = parser.parse_args()

# current_dir = os.getcwd()
# print("Current working directory:", current_dir)

# Deploy using a config file
deploy_with_config(
    config_file_path="workspace/config.yml",
    token_credential=DefaultAzureCredential(),
    environment=args.Environment
)
