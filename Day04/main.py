age = 21
if 18 <= age <= 65:
    print("Eligible")
    
name = ""
is_banned = False
has_name = name != ""
allowed = not is_banned #is not banned or is_banned=false

user = "drafter1984"
user_pass = "tcap"

ent_user = input("user namr: ")
ent_pass = input("password: ")

if ent_user== user and ent_pass == user_pass:
    print("welcome")
elif ent_user == user:
    print("wrong password")
else:
    print("no user found.")
