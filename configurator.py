import pathlib
import os
from InquirerPy import inquirer
from InquirerPy.utils import color_print
import defines
import json

def take_input(config_file):
    model_name = inquirer.text(
        message="Enter model name as per provider:",
        validate=lambda result: len(result) > 0 or "Model name cannot be empty"
    ).execute()
    model_provider = inquirer.select(
        message="Select the model provider:",
        choices=["OpenAI", "Anthropic", "Google", "Ollama"],
        default="Google"
    ).execute()
    if model_provider != "Ollama":
        color_print([("yellow", f"Note: For {model_provider}, you need to provide the API key.")])
        api_key = inquirer.text(
            message="Enter your API key:",
            validate=lambda result: len(result) > 0 or "API key cannot be empty"
        ).execute()
    
    entry_details = {
        "model_name": model_name,
        "model_provider": model_provider,
        "api_key": api_key
    }
    return entry_details
    

def ensure_conig_files() -> None:
    if not os.path.exists(defines.SYSTEM_CONFIG_PATH):
        inquirer.confirm(message="Configuration files not found. Do you want to create them? ", default=True).execute()
        os.makedirs(defines.SYSTEM_CONFIG_PATH)
        pathlib.Path(defines.API_CONFIG_PATH).touch()
        

def configure_api():
    ensure_conig_files()   
    with open(defines.API_CONFIG_PATH, 'r') as f:
        if os.stat(defines.API_CONFIG_PATH).st_size == 0:
            config_file = []
        else:
            config_file = json.load(f)
    
    proceed = True
    
    if not config_file:
        color_print([("yellow", "No existing API configuration found. Please enter your API details.")])
        entry_details = take_input(config_file)
        config_file.append(entry_details)
        with open(defines.API_CONFIG_PATH, 'w') as f:
            json.dump(config_file, f, indent=4)
            
        proceed = inquirer.confirm(message="API configuration saved successfully. Do you want to add another configuration? ", default=False).execute()
            
    
    while proceed:
        color_print([("yellow", "Existing API configuration found:")])
        for idx, entry in enumerate(config_file):
            color_print([("cyan", f"{idx + 1}. Model Name: {entry['model_name']}, Provider: {entry['model_provider']}")])
        
        action = inquirer.select(
            message="What would you like to do?",
            choices=[
                "Add a new API configuration",
                "Edit an existing API configuration",
                "Delete an existing API configuration",
                "Exit"
            ],
            default="Exit"
        ).execute()
        
        if action == "Add a new API configuration":
            entry_details = take_input(config_file)
            config_file.append(entry_details)
            with open(defines.API_CONFIG_PATH, 'w') as f:
                json.dump(config_file, f, indent=4)
        elif action == "Edit an existing API configuration":
            selected_index = inquirer.select(
                message="Select the configuration to edit:",
                choices=[f"{idx + 1}. {entry['model_name']}" for idx, entry in enumerate(config_file)],
                default="1"
            ).execute()
            selected_index = int(selected_index.split('.')[0]) - 1
            entry_details = take_input(config_file)
            config_file[selected_index] = entry_details
            with open(defines.API_CONFIG_PATH, 'w') as f:
                json.dump(config_file, f, indent=4)
        elif action == "Delete an existing API configuration":
            selected_index = inquirer.select(
                message="Select the configuration to delete:",
                choices=[f"{idx + 1}. {entry['model_name']}" for idx, entry in enumerate(config_file)],
                default="1"
            ).execute()
            selected_index = int(selected_index.split('.')[0]) - 1
            del config_file[selected_index]
            with open(defines.API_CONFIG_PATH, 'w') as f:
                json.dump(config_file, f, indent=4)
        else:
            color_print([("green", "Exiting without changes.")])
            return
            
        proceed = inquirer.confirm(message="Do you want to perform another action? ", default=True).execute()
        
    
    
    