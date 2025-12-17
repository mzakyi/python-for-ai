# Simple example of classes in Python
class Animal:
    def __init__(self,name):
        self.name = name
    
    def eat(self):
        return f"{self.name} is eating."
    
    def sleep(self):
        return f"{self.name} is sleeping."





#Without classes - data and functions are separate
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    def get_info(self):
        return f"{self.name} is a {self.breed}"
    
class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color
    def get_info(self):
        return f"{self.name} is a {self.color} cat"
dog1 = Dog(name="Jerry", breed="Beagle")    
cat1 = Cat(name="Tom", color="Gray")


dog_info = dog1.get_info()  # Accessing method of Dog instance
cat_info = cat1.get_info()  # Accessing method of Cat instance


#Real World Situation
class APIConfig:
    def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1/"

# Create different configurations
# Using default parameters
dev_config = APIConfig(api_key="sk-dev-key", model="gpt-3.5-turbo", max_tokens=200)

# Using all named parameters
prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=500)

# Access the configurations
print(f"Dev Config: Model={dev_config.model}")
print(f"Prod Config: Model={prod_config.model}")
print(f"Dev Config: Max Tokens={dev_config.max_tokens}")