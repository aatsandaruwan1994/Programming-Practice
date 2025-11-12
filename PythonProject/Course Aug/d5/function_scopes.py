z = 20

def test_scopes():
    global z
    z= 10

    print(f"I know you - {z}")

# global state

test_scopes()
print(z)