# ============================================
# STRING METHODS 🔤
# ============================================

text = "hello world"

print(text.upper())        # HELLO WORLD
print(text.lower())        # hello world
print(text.title())        # Hello World
print(text.capitalize())   # Hello world

print(text.replace("world", "Python"))  # hello Python
print(text.split())        # ['hello', 'world']
print(text.find("world"))  # 6

print(text.startswith("hello"))  # True
print(text.endswith("world"))    # True

print(text.strip())        # remove spaces