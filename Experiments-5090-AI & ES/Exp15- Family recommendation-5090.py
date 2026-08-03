parent = {
    "John":["Alice","Bob"],
    "Alice":["Charlie"]
}

def is_parent(p,c):
    return c in parent.get(p,[])

def grandparent(g,c):
    for child in parent.get(g,[]):
        if is_parent(child,c):
            return True
    return False

print("John is parent of Alice:", is_parent("John","Alice"))
print("John is grandparent of Charlie:", grandparent("John","Charlie"))
