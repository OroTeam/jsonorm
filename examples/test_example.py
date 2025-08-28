from json2orm import Database, Model

# ---------------------------
# Setup test database
# ---------------------------
db = Database("test_db.json")  # Separate DB for testing


# ---------------------------
# Define test models
# ---------------------------
class User(Model):
    table_name = "users"


class Post(Model):
    table_name = "posts"


# ---------------------------
# Basic CRUD Test
# ---------------------------

print("== Create users ==")
u1 = User.create(name="Ali", email="ali@test.com")
u2 = User.create(name="Sara", email="sara@test.com")
print([u.name for u in User.all()])  # ➝ ['Ali', 'Sara']


print("\n== Get user by field ==")
ali = User.get(name="Ali")
print(ali.email)  # ➝ ali@test.com


print("\n== Update user ==")
ali.email = "ali_updated@test.com"
ali.save()
ali2 = User.get(id=1)
print(ali2.email)  # ➝ ali_updated@test.com


print("\n== Delete user ==")
u2.delete()
print([u.name for u in User.all()])  # ➝ ['Ali']


# ---------------------------
# Test multiple models
# ---------------------------

print("\n== Create posts ==")
p1 = Post.create(title="First Post", content="Hello World", user_id=ali.id)
p2 = Post.create(title="Second Post", content="Next Post", user_id=ali.id)

all_posts = Post.all()
print([p.title for p in all_posts])  # ➝ ['First Post', 'Second Post']


print("\n== Get post by field ==")
p = Post.get(title="First Post")
print(p.content)  # ➝ Hello World


print("\n== Update post ==")
p.content = "Hello everyone!"
p.save()
p_check = Post.get(id=p.id)
print(p_check.content)  # ➝ Hello everyone!


print("\n== Delete post ==")
p2.delete()
print([p.title for p in Post.all()])  # ➝ ['First Post']


# ---------------------------
# Edge cases
# ---------------------------

print("\n== Get non-existing user ==")
not_found = User.get(name="Reza")
print(not_found)  # ➝ None
