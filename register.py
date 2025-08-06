# from app.database.connection import SessionLocal
# from app.models.user import User

# db = SessionLocal()

# # Check if user already exists
# existing_user = db.query(User).filter(
#     (User.email == "test4@example.com") | (User.phone == "9632587412")
# ).first()


# if existing_user:
#     print("User already exists:", existing_user)
# else:
#     new_user = User(
#         name="User",
#         email="test4@example.com",
#         phone="9632587412",
#         password="tush@12345"
#     )
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     print("User created:", new_user)
