# ============================================
# DICTIONARY METHODS 🧠
# ============================================

person = {
    "name": "Alice",
    "age": 25
}

print(person.keys())      # dict_keys(['name', 'age'])
print(person.values())    # dict_values(['Alice', 25])
print(person.items())     # key-value pairs

person["city"] = "NY"     # add new key
person.update({"age": 30})  # update value

print(person.get("name"))   # safe access
person.pop("age")           # remove key

print(person)